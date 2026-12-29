from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json
import re
import tempfile
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile

from scripts import catalog, package_release as release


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
                             for p in refs.glob("*.md")), 149)

    def test_pattern_prompts(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records, _ = json.JSONDecoder().raw_decode(html.split("const data = ", 1)[1])
        self.assertEqual(len(records), 165)
        self.assertEqual(len({record["title"] for record in records}), len(records))
        guide = (release.SOURCE / "kitty/references/transitions.md").read_text(encoding="utf8")
        names = re.findall(r"^### (.+)$", guide.split("## Named effects")[1], re.M)
        effect_keys, _ = json.JSONDecoder().raw_decode(html.split("const effectKeys = ", 1)[1])
        self.assertEqual(len(names), 19)
        self.assertCountEqual(effect_keys, [r["key"] for r in records
                                            if any(n.lower() in r["title"].lower() for n in names)])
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

    def test_gallery_matches_kitty_and_readme(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records, _ = json.JSONDecoder().raw_decode(html.split("const data = ", 1)[1])
        readme = (release.ROOT / "README.md").read_text(encoding="utf8")
        refs = release.SOURCE / "kitty/references"
        categories = [
            ("u", "ux", "ux-laws", 24),
            ("c", "components", "components", 31),
            ("t", "transitions", "transitions", 36),
            ("a", "animations", "premium-animations", 10),
            ("m", "motion", "motion-effects", 20),
            ("p", "mobile", "mobile-web", 18),
            ("q", "polish", "design-polish", 17),
            ("s", "themes", "themes", 9),
        ]
        shared = {"Flipping chevron": "c9", "Morphing icons": "m8", "Overshoot toggle": "m18"}
        by_key = {d["key"]: d for d in records}
        for i, (prefix, slug, guide, count) in enumerate(categories):
            with self.subTest(guide=guide):
                text = (refs / (guide + ".md")).read_text(encoding="utf8")
                rows = re.findall(r"^\| (\d+) \| \*\*(.+?)\*\*", text, re.M)
                titles = {int(n): name.replace("`", "") for n, name in rows}
                self.assertEqual(len(titles), len(rows))
                if guide == "transitions":
                    for name in re.findall(r"^### (.+)$", text.split("## Named effects")[1], re.M):
                        if name in shared:
                            self.assertIn(name.lower(), by_key[shared[name]]["title"].lower())
                        else:
                            titles[len(titles) + 1] = name
                self.assertEqual(set(titles), set(range(1, count + 1)))
                expected = {prefix + str(n): name for n, name in titles.items()}
                actual = {d["key"]: d["title"] for d in records if d["i"] == i}
                self.assertEqual(actual, expected)
        for d in records:
            with self.subTest(key=d["key"]):
                self.assertEqual(d["prompt"].split("\n\n")[0], d["title"])
                self.assertTrue(d["info"]["Check"].strip())

    def test_catalog(self):
        records, tree, tags = catalog.load()
        keys = {d["key"] for d in records}
        rows = list(catalog.groups(tree))
        inputs = {f"p{i}" for i in (1, 3, 5, 7, 9)}
        touch = {f"p{i}" for i in (2, 4, 6, 8, 10)}
        navigation = {f"p{i}" for i in range(11, 19)}
        self.assertTrue((inputs | touch | navigation) <= set(tags["mobile"].split()))
        expected = {
            "ux": ("UX Laws", {f"u{i}" for i in range(1, 25)}),
            "components": ("Components", {f"c{i}" for i in range(1, 32)} | inputs | navigation),
            "motion": ("Motion", {k for k in keys if k.startswith(("t", "a", "m"))}),
            "polish": ("Polish", {f"q{i}" for i in range(1, 18)} | touch),
            "themes": ("Themes", {f"s{i}" for i in range(1, 10)}),
        }
        self.assertEqual(list(tree), list(expected))
        for slug, (name, members) in expected.items():
            self.assertEqual(tree[slug]["name"], name)
            self.assertCountEqual([k for group, _, _, ids in rows if group == slug for k in ids], members)
        self.assertCountEqual([k for *_, ids in rows for k in ids], keys)
        self.assertEqual(len(rows), 125)
        self.assertIn(("components", "Navigation", "Bottom navigation",
                       [f"p{n}" for n in range(11, 19)]), rows)
        for tag in [*tags["styles"].values(), *(v for v in tags.values() if isinstance(v, str))]:
            self.assertTrue(set(tag.split()) <= keys)
        self.assertTrue(set(tags["mobileOnly"].split()).isdisjoint(tags["desktopOnly"].split()))
        for category, area, family, ids in rows:
            self.assertEqual(bool(family), len(ids) > 1)
            for key in ids:
                self.assertIn(catalog.GUIDES[key[0]], release.REFERENCES)
        index, table = catalog.generate()
        self.assertEqual(catalog.INDEX.read_text(encoding="utf8"), index)
        self.assertIn(table, (release.ROOT / "README.md").read_text(encoding="utf8"))

    def test_mobile_navigation(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records, _ = json.JSONDecoder().raw_decode(html.split("const data = ", 1)[1])
        nav = [r for r in records if r["section"] == "Bottom navigation"]
        self.assertEqual([r["key"] for r in nav], [f"p{i}" for i in range(11, 19)])
        self.assertTrue(all(r["i"] == 5 for r in nav))
        checks, _ = json.JSONDecoder().raw_decode(html.split("const navChecks = ", 1)[1])
        self.assertEqual(len(checks), 5)
        self.assertIn("safe-area-inset-bottom", " ".join(checks))

    def test_themes(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records, _ = json.JSONDecoder().raw_decode(html.split("const data = ", 1)[1])
        themes = {r["key"]: r["title"] for r in records if r["i"] == 7}
        guide = (release.SOURCE / "kitty/references/themes.md").read_text(encoding="utf8")
        entries = re.findall(r"^\| (\d+) \| \*\*(.+?)\*\*", guide, re.M)
        self.assertEqual(len(entries), 9)
        self.assertEqual(themes, {"s" + number: title for number, title in entries})

    def test_comparison_coverage(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records, _ = json.JSONDecoder().raw_decode(html.split("const data = ", 1)[1])
        by_key = {r["key"]: r for r in records}
        comparisons = html.split("const originals = {", 1)[1].split("};", 1)[0]
        keys = re.findall(r"^  ([ucp]\d+):", comparisons, re.M)
        self.assertEqual(len(set(keys)), 25)
        self.assertTrue(set(keys) <= by_key.keys())
        for prefix, guide, count in [("u", "ux-laws", 24), ("c", "components", 31)]:
            text = (release.SOURCE / f"kitty/references/{guide}.md").read_text(encoding="utf8")
            entries = re.findall(r"^\| (\d+) \| \*\*(.+?)\*\*", text, re.M)
            self.assertEqual(len(entries), count)
            for number, name in entries:
                key = prefix + number
                self.assertIn(key, by_key)
                if int(number) > 20:
                    self.assertIn(key, keys)
                    self.assertEqual(name, by_key[key]["title"])

    def test_skill_payload(self):
        for path in release.SOURCE.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
            if path.is_file():
                self.assertIn(path.suffix, {".md", ".yaml", ".svg"}, path)
                self.assertFalse(path.stat().st_mode & 0o111, path)
        self.assertFalse((release.ROOT / "scripts/install.py").exists())

    def test_install_command(self):
        for name in ["README.md", "INSTALL.md", "index.html", "SECURITY.md"]:
            text = (release.ROOT / name).read_text(encoding="utf8")
            self.assertNotIn("scripts/install.py", text)
        command = 'npx skills@1.12.2 add tharidul/kitty-ui-designs --skill "*" --copy'
        for name in ["README.md", "INSTALL.md", "faq.html"]:
            self.assertIn(command, (release.ROOT / name).read_text(encoding="utf8"))
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        preview = html.split('<code id="install-command">', 1)[1].split("</code>", 1)[0]
        self.assertEqual(re.sub(r"</?span>", "", preview), command)
        self.assertIn('data-copy="install-command"', html)

    def test_accessibility(self):
        page = (release.ROOT / "accessibility.html").read_text()
        guide = (release.SOURCE / "kitty/references/accessibility.md").read_text()
        ids = {"CHK-13", "CHK-14", "CHK-15", "GAP-02"}
        self.assertEqual(set(re.findall(r"^### (\S+)", guide, re.M)), ids)
        for key in ids:
            self.assertIn(f'id="case-{key}"', page)
            self.assertIn(f"$kitty-audit accessibility {key}", page)

    def test_archive(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            output = Path(tmp)
            release.package("1.0.0", output)
            with ZipFile(next(output.glob("*.zip"))) as archive:
                names = {p.split("/", 1)[1] for p in archive.namelist()}
                expected = {(Path("skills") / name / f).as_posix()
                            for name in release.NAMES for f in release.skill_files(name)}
                self.assertIn("accessibility.html", names)
                self.assertEqual(len(expected), 43)
                self.assertEqual({p for p in names if p.startswith("skills/")}, expected)
                self.assertNotIn("scripts/install.py", names)
                self.assertIsNone(archive.testzip())
            with self.assertRaises(FileExistsError):
                release.package("1.0.0", output)
            with self.assertRaises(ValueError):
                release.package("../escape", output)
