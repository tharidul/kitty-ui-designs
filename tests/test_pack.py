from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json
import re
import tempfile
import unittest
from zipfile import ZipFile

from scripts import package_release as release


class PackTest(unittest.TestCase):
    def test_commands(self):
        self.assertEqual(len(set(release.NAMES)), 11)
        for name in release.NAMES:
            text = (release.SOURCE / name / "SKILL.md").read_text(encoding="utf8")
            self.assertIn("name: " + name + "\n", text)
            if name != "kitty":
                self.assertIn("../kitty/SKILL.md", text)

    def test_references(self):
        refs = release.SOURCE / "kitty/references"
        self.assertEqual({p.stem for p in refs.glob("*.md")}, set(release.REFERENCES))
        self.assertEqual(sum(len(re.findall(r"^\| [0-9]+ \|", p.read_text(encoding="utf8"), re.M))
                             for p in refs.glob("*.md")), 117)

    def test_pattern_prompts(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records, _ = json.JSONDecoder().raw_decode(html.split("const data = ", 1)[1])
        self.assertEqual(len(records), 117)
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
                self.assertEqual(len(expected), 29)
                self.assertEqual({p for p in names if p.startswith("skills/")}, expected)
                self.assertNotIn("scripts/install.py", names)
                self.assertIsNone(archive.testzip())
            with self.assertRaises(FileExistsError):
                release.package("1.0.0", output)
            with self.assertRaises(ValueError):
                release.package("../escape", output)
