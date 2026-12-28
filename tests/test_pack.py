from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json
import re
import tempfile
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile

from scripts import package_release as release


class PackTest(unittest.TestCase):
    def test_commands(self):
        self.assertEqual(len(set(release.NAMES)), 11)
        self.assertEqual({p.parent.name for p in release.SOURCE.glob("*/SKILL.md")},
                         set(release.NAMES))
        readme = (release.ROOT / "README.md").read_text(encoding="utf8")
        for name in release.NAMES:
            text = (release.SOURCE / name / "SKILL.md").read_text(encoding="utf8")
            header, body = text.split("\n---\n", 1)
            self.assertTrue(header.startswith(f"---\nname: {name}\ndescription: "))
            description = header.split("description: ", 1)[1].splitlines()[0]
            self.assertTrue(0 < len(description) <= 1024)
            self.assertIn(f"/{name} ", description)
            self.assertLessEqual(len(body.encode()), 24000)
            self.assertIn(f"| `${name}` | `/{name}` |", readme)
            if name != "kitty":
                self.assertIn("../kitty/SKILL.md", body)
                self.assertIn(f"`{name[6:]}` prepended", body)
                self.assertFalse((release.SOURCE / name / "references").exists())

    def test_codex_metadata(self):
        icon = (release.SOURCE / "kitty/assets/kitty.svg").read_bytes()
        self.assertEqual(ElementTree.fromstring(icon).tag, "{http://www.w3.org/2000/svg}svg")
        for name in release.NAMES:
            root = release.SOURCE / name
            meta = (root / "agents/openai.yaml").read_text(encoding="utf8")
            self.assertIn(f'default_prompt: "${name} ', meta)
            self.assertIn('brand_color: "#F66491"', meta)
            self.assertEqual("allow_implicit_invocation: false" in meta, name != "kitty")
            for field in ("icon_small", "icon_large"):
                self.assertIn(f'{field}: "./assets/kitty.svg"', meta)
            self.assertEqual((root / "assets/kitty.svg").read_bytes(), icon)

    def test_claude_hints(self):
        self.assertEqual(set(release.HINTS), set(release.NAMES))
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            release.package("1.0.0", Path(tmp), claude_code=True)
            with ZipFile(next(Path(tmp).glob("*-claude-code.zip"))) as archive:
                for name, hint in release.HINTS.items():
                    source = (release.SOURCE / name / "SKILL.md").read_text(encoding="utf8")
                    path = f"kitty-ui-designs-1.0.0-claude-code/skills/{name}/SKILL.md"
                    content = archive.read(path).decode()
                    field = "argument-hint: " + json.dumps(hint) + "\n"
                    self.assertEqual(content.count(field), 1)
                    self.assertEqual(content.replace(field, ""), source)

    def test_references(self):
        refs = release.SOURCE / "kitty/references"
        self.assertEqual({p.stem for p in refs.glob("*.md")}, set(release.REFERENCES))
        self.assertEqual(sum(len(re.findall(r"^\| [0-9]+ \|", p.read_text(encoding="utf8"), re.M))
                             for p in refs.glob("*.md")), 117)

    def test_pattern_prompts(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records, _ = json.JSONDecoder().raw_decode(html.split("const data = ", 1)[1])
        self.assertEqual(len(records), 124)
        self.assertEqual(len({record["title"] for record in records}), len(records))
        guide = (release.SOURCE / "kitty/references/transitions.md").read_text(encoding="utf8")
        names = re.findall(r"^### (.+)$", guide.split("## Named effects")[1], re.M)
        self.assertEqual(len(names), 10)
        for name in names:
            matches = [r for r in records if name.lower() in r["title"].lower()]
            self.assertEqual(len(matches), 1, name)
        self.assertEqual(len({record["key"] for record in records}), len(records))
        prompts = [record["prompt"].strip() for record in records]
        for record in records:
            with self.subTest(pattern=record["key"]):
                title, instructions = record["prompt"].split("\n\n", 1)
                self.assertTrue(title.strip())
                self.assertTrue(instructions.strip())
                self.assertNotIn("</script", instructions.lower())
        self.assertEqual(len(set(prompts)), len(records))

    def test_local_setup(self):
        for name in ["README.md", "INSTALL.md", "index.html", "SECURITY.md"]:
            text = (release.ROOT / name).read_text(encoding="utf8")
            self.assertNotIn("scripts/install.py", text)
            self.assertNotIn("npx skills add", text)

    def test_archive(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            output = Path(tmp)
            release.package("1.0.0", output)
            with ZipFile(next(output.glob("*.zip"))) as archive:
                names = {p.split("/", 1)[1] for p in archive.namelist()}
                expected = {(Path("skills") / name / f).as_posix()
                            for name in release.NAMES for f in release.skill_files(name)}
                self.assertEqual(len(expected), 40)
                self.assertEqual({p for p in names if p.startswith("skills/")}, expected)
                self.assertNotIn("scripts/install.py", names)
                self.assertIsNone(archive.testzip())
            with self.assertRaises(FileExistsError):
                release.package("1.0.0", output)
            with self.assertRaises(ValueError):
                release.package("../escape", output)
