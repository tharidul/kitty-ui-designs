from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import json
import re
import tempfile
import unittest
from unittest.mock import patch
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
        self.assertEqual(sum(len(re.findall(r"^\| c?[0-9]+ \|", p.read_text(encoding="utf8"), re.M))
                             for p in refs.glob("*.md")), 149)

    def test_pattern_prompts(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records = catalog.load()[0]
        self.assertEqual(len(records), 208)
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

    def test_project_design_guidance(self):
        rule = catalog.read("promptDefaults")["projectDesign"]
        for name in ("AGENTS.md", "DESIGN.md", "theme configuration", "design tokens",
                     "existing components", "globals.css", "global.css", "only where"):
            self.assertIn(name, rule)
        core = (release.SOURCE / "kitty/SKILL.md").read_text(encoding="utf8")
        self.assertEqual(core.count(rule), 1)
        self.assertEqual(catalog.component_recipes().count(rule), 80)
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        self.assertNotIn("function patternInstructions", html)
        self.assertEqual(html, catalog.web_catalog())
        for d in catalog.load()[0]:
            self.assertEqual(catalog.prompt_text(d).count(rule), 1)

    def test_application_prompts(self):
        records, tree, _ = catalog.load()
        categories = {key: slug for slug, _, _, keys in catalog.groups(tree) for key in keys}
        rules = catalog.read("promptDefaults")
        guide = catalog.INDEX.with_name("prompts.md").read_text(encoding="utf8")
        self.assertEqual(guide, catalog.application_prompts())
        self.assertEqual(set(rules["intent"]), {"ux", "motion", "polish", "themes"})
        entries = re.findall(r"^### (\w+)\n\n(.*?)(?=^## |^### |\Z)", guide, re.M | re.S)
        self.assertCountEqual([key for key, _ in entries],
                              [k for k, slug in categories.items() if slug != "components"])
        entries = dict(entries)
        self.assertEqual(len(entries), 128)
        for d in records:
            key = d["key"]
            if key not in entries:
                continue
            with self.subTest(key=key):
                body = entries[key].strip()
                self.assertEqual(body.count(rules["projectDesign"]), 1)
                self.assertIn(rules["intent"][categories[key]], body)
                self.assertIn(d["info"]["Check"], body)
                self.assertIn(d["prompt"].split("\n\n", 1)[1], body)
                self.assertNotRegex(body.lower(), r"standalone|before and after|runnable example|build it from scratch")
        self.assertNotRegex(entries["q1"], r"Your collection|saved prints|View prints")
        self.assertIn("shared edges", entries["q1"])
        self.assertIn("reduced motion", entries["m18"])
        self.assertIn("scoped design tokens", entries["s2"])

    def test_gallery_matches_kitty_and_readme(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records = catalog.load()[0]
        readme = (release.ROOT / "README.md").read_text(encoding="utf8")
        refs = release.SOURCE / "kitty/references"
        categories = [
            ("u", "ux", "ux-laws", 24),
            ("c", "components", "components", 74),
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
                if guide == "components":
                    polish = (refs / "design-polish.md").read_text(encoding="utf8")
                    moved = re.findall(r"^\| c(22|23) \| \*\*(.+?)\*\*", polish, re.M)
                    self.assertEqual({n for n, _ in moved}, {"22", "23"})
                    self.assertFalse({22, 23}.intersection(titles))
                    titles.update({int(n): title for n, title in moved})
                    for title, n in re.findall(r"^### (.+?) \(`c(\d+)`\)$", text, re.M):
                        if int(n) >= 32:
                            titles[int(n)] = title
                    self.assertTrue(text.endswith(catalog.component_recipes()))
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
        form_rules = inputs | {"c22", "c23"}
        touch = {f"p{i}" for i in (2, 4, 6, 8, 10)}
        navigation = {f"p{i}" for i in range(11, 19)}
        self.assertTrue((inputs | touch | navigation) <= set(tags["mobile"].split()))
        expected = {
            "ux": ("UX Laws", {f"u{i}" for i in range(1, 25)}),
            "components": ("Components", {f"c{i}" for i in range(1, 75)} - form_rules | navigation),
            "motion": ("Motion", {k for k in keys if k.startswith(("t", "a", "m"))}),
            "polish": ("Polish", {f"q{i}" for i in range(1, 18)} | touch | form_rules),
            "themes": ("Themes", {f"s{i}" for i in range(1, 10)}),
        }
        self.assertEqual(set(tree["polish"]["sections"]["Forms & Inputs"]), form_rules)
        self.assertEqual(list(tree), list(expected))
        for slug, (name, members) in expected.items():
            self.assertEqual(tree[slug]["name"], name)
            self.assertCountEqual([k for group, _, _, ids in rows if group == slug for k in ids], members)
        self.assertCountEqual([k for *_, ids in rows for k in ids], keys)
        self.assertEqual(sum(len(ids) for *_, ids in rows), 208)
        self.assertEqual(sum(len(c["sections"]) for c in tree.values()), 37)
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
        self.assertCountEqual(re.findall(r"^- .*?\(`(\w+)`\)", index, re.M), keys)
        for slug, category in tree.items():
            sections = [catalog.section_slug(name) for name in category["sections"]]
            self.assertEqual(len(set(sections)), len(sections))
            for section in sections:
                self.assertIn(f"?category={slug}&section={section}#library", table)
        self.assertEqual(catalog.INDEX.read_text(encoding="utf8"), index)
        self.assertIn(table, (release.ROOT / "README.md").read_text(encoding="utf8"))

    def test_component_recipes(self):
        records, tree, _ = catalog.load()
        recipes = catalog.component_recipes()
        keys = {key for slug, _, _, ids in catalog.groups(tree) if slug == "components" for key in ids}
        self.assertEqual(len(keys), 80)
        self.assertCountEqual(re.findall(r"^### .*?\(`(\w+)`\)$", recipes, re.M), keys)
        for record in records:
            if record["key"] in keys:
                self.assertIn(record["prompt"].split("\n\n", 1)[1], recipes)
                self.assertIn(record["info"]["Check"], recipes)

    def test_component_commands(self):
        records, tree, _ = catalog.load()
        guide = catalog.INDEX.with_name("components.md").read_text(encoding="utf8")
        rules, checks = catalog.read("promptDefaults"), catalog.read("navChecks")
        keys = {k for slug, _, _, ids in catalog.groups(tree) if slug == "components" for k in ids}
        self.assertCountEqual(re.findall(r"^`\$kitty-components build (\w+)`", guide, re.M), keys)
        self.assertCountEqual(re.findall(r"`/kitty-components build (\w+)`$", guide, re.M), keys)
        layouts = set()
        for d in records:
            key = d["key"]
            if key not in keys:
                continue
            with self.subTest(key=key):
                layout = d["info"]["Layout"]
                self.assertTrue(layout.strip())
                self.assertNotIn(layout, layouts)
                layouts.add(layout)
                prompt = catalog.component_prompt(d, rules, checks)
                commands = f"`$kitty-components build {key}` · `/kitty-components build {key}`"
                self.assertIn(f"(`{key}`)\n\n{commands}\n\n{prompt}\n", guide)
                if key == "c58":
                    for requirement in ("12px", "Cancel and Save", "8px", "Escape"):
                        self.assertIn(requirement, layout)
                if key.startswith("p"):
                    self.assertIn(rules["create" if key == "p14" else "destinations"], prompt)
                    self.assertIn(" ".join(checks), prompt)
        self.assertIn("build|prompt|audit", release.HINTS["kitty-components"])

    def test_component_shortcut_references(self):
        shortcut = (release.SOURCE / "kitty-components/SKILL.md").read_text(encoding="utf8")
        self.assertIn("fix|build|prompt|audit", release.HINTS["kitty-components"])
        records = {r["key"]: r for r in catalog.load()[0]}
        self.assertEqual(records["c32"]["title"], "Primary button")
        for key in re.findall(r"\b[ucatm]\d+\b", shortcut):
            with self.subTest(key=key):
                title = records[key]["title"]
                guide = catalog.INDEX.with_name(catalog.GUIDES[key[0]] + ".md")
                target = (f"### {title} (`{key}`)" if key.startswith("c")
                          else f"| {key[1:]} | **{title}** |")
                self.assertIn(target, guide.read_text(encoding="utf8"))

    def test_foundation_components(self):
        records, tree, _ = catalog.load()
        titles = {d["title"] for d in records if d["i"] == 0}
        components = {d["key"]: d for d in records if d["i"] == 1}
        reference = catalog.component_recipes()
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        demos = html.split("function mountFoundation(", 1)[1].split("function mount(", 1)[0]
        self.assertCountEqual(re.findall(r"case (\d+):", demos), [str(n) for n in range(32, 75)])
        for n in range(32, 75):
            key = f"c{n}"
            with self.subTest(key=key):
                component = components[key]
                self.assertIn(key, tree["components"]["sections"][component["section"]])
                principle = component["info"]["UX principle"]
                law, application = principle.split(" — ", 1)
                self.assertIn(law, titles)
                self.assertTrue(application.strip())
                self.assertIn(principle, reference)

    def test_mobile_navigation(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records = catalog.load()[0]
        nav = [r for r in records if r["section"] == "Bottom navigation"]
        self.assertEqual([r["key"] for r in nav], [f"p{i}" for i in range(11, 19)])
        self.assertTrue(all(r["i"] == 5 for r in nav))
        checks, _ = json.JSONDecoder().raw_decode(html.split("const navChecks = ", 1)[1])
        self.assertEqual(len(checks), 5)
        self.assertIn("safe-area-inset-bottom", " ".join(checks))

    def test_themes(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records = catalog.load()[0]
        themes = {r["key"]: r["title"] for r in records if r["i"] == 7}
        guide = (release.SOURCE / "kitty/references/themes.md").read_text(encoding="utf8")
        entries = re.findall(r"^\| (\d+) \| \*\*(.+?)\*\*", guide, re.M)
        self.assertEqual(len(entries), 9)
        self.assertEqual(themes, {"s" + number: title for number, title in entries})

    def test_ux_law_guidance(self):
        records, _, _ = catalog.load()
        laws = [r for r in records if r["i"] == 0]
        self.assertEqual(len(laws), 24)
        guide = (release.SOURCE / "kitty/references/ux-laws.md").read_text(encoding="utf8")
        for law in laws:
            with self.subTest(law=law["key"]):
                info = law["info"]
                self.assertEqual(list(info), ["Main idea", "When it helps", "Example", "Check"])
                expected = " | ".join([law["key"][1:], "**" + law["title"] + "**",
                                       info["Main idea"], info["When it helps"],
                                       law["prompt"].split("\n\n", 1)[1], info["Check"]])
                self.assertIn("| " + expected + " |", guide)

    def test_comparison_coverage(self):
        html = (release.ROOT / "index.html").read_text(encoding="utf8")
        records = catalog.load()[0]
        by_key = {r["key"]: r for r in records}
        comparisons = html.split("const originals = {", 1)[1].split("};", 1)[0]
        keys = re.findall(r"^  ([ucp]\d+):", comparisons, re.M)
        interactive = json.loads(html.split("const interactiveLaws = new Set(", 1)[1].split(");", 1)[0])
        self.assertFalse(set(keys).intersection(interactive))
        keys.extend(interactive)
        products = json.loads(html.split("const productDemos = new Set(", 1)[1].split(");", 1)[0])
        components = {key for slug, _, _, ids in catalog.groups(catalog.load()[1])
                      if slug == "components" for key in ids}
        self.assertTrue(set(products) <= components)
        self.assertTrue(components.isdisjoint(keys))
        self.assertEqual(len(set(keys)), 16)
        self.assertTrue(set(keys) <= by_key.keys())
        for prefix, guide, count in [("u", "ux-laws", 24), ("c", "components", 29)]:
            text = (release.SOURCE / f"kitty/references/{guide}.md").read_text(encoding="utf8")
            entries = re.findall(r"^\| (\d+) \| \*\*(.+?)\*\*", text, re.M)
            self.assertEqual(len(entries), count)
            for number, name in entries:
                key = prefix + number
                self.assertIn(key, by_key)
                if int(number) > 20:
                    self.assertIn(key, keys + products)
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

    def test_generated_outputs(self):
        self.assertEqual(catalog.stale_files(), [])
        html = (release.ROOT / "index.html").read_text()
        cards, _ = json.JSONDecoder().raw_decode(html.split("const data = ", 1)[1])
        by_key = {item["key"]: item for item in cards}
        self.assertEqual(len(by_key), 208)
        for record in catalog.load()[0]:
            self.assertEqual(by_key[record["key"]]["prompt"], catalog.prompt_text(record))
        with patch.object(catalog, "outputs", return_value=[(catalog.INDEX, "stale")]):
            self.assertEqual(catalog.stale_files(), ["skills/kitty/references/catalog.md"])
            with self.assertRaisesRegex(ValueError, "stale"):
                release.package("1.0.0", release.ROOT)

    def test_component_boundaries(self):
        records, tree, _ = catalog.load()
        sections = tree["components"]["sections"]
        self.assertEqual(sections["Buttons & Actions"], [f"c{n}" for n in range(32, 39)])
        self.assertIn("c25", sections["Cards & Content"])
        self.assertTrue({"c11", "c15"} <= set(sections["Selection"]))
        for record in records:
            if "control" not in record:
                continue
            prompt = catalog.prompt_text(record)
            self.assertIn(record["control"]["label"], prompt)
            self.assertNotIn(record["example"], prompt)
            self.assertNotRegex(prompt, r"Coastal walks|white panel|newsletter|order total")

    def test_archive(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            output = Path(tmp)
            release.package("1.0.0", output)
            with ZipFile(next(output.glob("*.zip"))) as archive:
                names = {p.split("/", 1)[1] for p in archive.namelist()}
                expected = {(Path("skills") / name / f).as_posix()
                            for name in release.NAMES for f in release.skill_files(name)}
                self.assertIn("accessibility.html", names)
                self.assertEqual(len([p for p in names if p.startswith("catalog/patterns/")]), 208)
                self.assertTrue({"catalog/rules.json", "tests/gallery.cjs", "tests/interactions.cjs", "MAINTENANCE.md"} <= names)
                self.assertEqual(len(expected), 44)
                self.assertEqual({p for p in names if p.startswith("skills/")}, expected)
                self.assertNotIn("scripts/install.py", names)
                self.assertIsNone(archive.testzip())
            with self.assertRaises(FileExistsError):
                release.package("1.0.0", output)
            with self.assertRaises(ValueError):
                release.package("../escape", output)
