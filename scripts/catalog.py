"""Generate the offline gallery, skill guides and README table from catalog records."""
import argparse
import json
from functools import lru_cache
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "skills/kitty/references/catalog.md"
GUIDES = dict(u="ux-laws", c="components", t="transitions", a="premium-animations",
              m="motion-effects", p="mobile-web", q="design-polish", s="themes")


CATALOG = ROOT / "catalog"


@lru_cache(maxsize=None)
def read(name):
    return json.loads((CATALOG / "rules.json").read_text(encoding="utf8"))[name]


@lru_cache(maxsize=1)
def load():
    categories = read("categories")
    tree = {slug: {"name": group["name"], "sections": {s: [] for s in group["sections"]}}
            for slug, group in categories.items()}
    records = []
    for path in sorted((CATALOG / "patterns").glob("*.json")):
        d = json.loads(path.read_text(encoding="utf8"))
        key = d["key"]
        if key != path.stem or not re.fullmatch(r"[a-z][0-9]+", key) or d["renderer"] != key:
            raise ValueError(f"Invalid pattern or renderer in {path}")
        if ("instructions" in d) == ("instructionField" in d):
            raise ValueError(f"Provide exactly one instruction source for {key}")
        if d["category"] == "components" and not d["info"].get("Layout"):
            raise ValueError(f"Missing component layout for {key}")
        body = d["info"][d["instructionField"]] if "instructionField" in d else d["instructions"]
        if not body.strip() or not d["info"]["Check"].strip():
            raise ValueError(f"Missing guidance for {key}")
        if "control" in d:
            style = read("buttonStyle")
            tone = d["control"]["tone"]
            paint = "text and icon" if key in ("c33", "c34", "c36") else "fill"
            layout = f" Use {tone} for the {paint}." + (" Use {radius}px corners, a {height}px minimum height, {fontSize}px semibold type"
                      " and a {focus}px focus ring.").format(**style)
            if key != "c36":
                layout += " Use {padding}px horizontal padding and a {gap}px icon gap.".format(**style)
            d["info"]["Layout"] += layout
        d["prompt"] = d["title"] + "\n\n" + body
        records.append(d)
    if len(records) != 208:
        raise ValueError(f"Expected 208 patterns, got {len(records)}")
    positions = set()
    for d in sorted(records, key=lambda item: item["order"]):
        position = (d["category"], d["group"], d["order"])
        if position in positions:
            raise ValueError(f"Duplicate section position: {position}")
        positions.add(position)
        entries = tree[d["category"]]["sections"][d["group"]]
        family = d["family"]
        if not family:
            entries.append(d["key"])
        elif entries and isinstance(entries[-1], list) and entries[-1][0] == family:
            entries[-1][1] += " " + d["key"]
        else:
            entries.append([family, d["key"]])
    return records, tree, read("catalogTags")


def groups(tree):
    for slug, category in tree.items():
        for section, entries in category["sections"].items():
            for entry in entries:
                family, members = entry if isinstance(entry, list) else ("", entry)
                yield slug, section, family, members.split()


def section_slug(label):
    return re.sub("[^a-z0-9]+", "-", label.lower())


def generate():
    records, tree, tags = load()
    titles = {item["key"]: item["title"] for item in records}
    rows = list(groups(tree))
    ids = [key for *_, keys in rows for key in keys]
    if sorted(ids) != sorted(titles) or len(titles) != len(records):
        raise ValueError("Every pattern needs a unique ID and exactly one place in the tree")
    lines = ["# Kitty pattern catalog", "",
             f"{len(records)} individual cards in {len(tree)} categories and {sum(len(c['sections']) for c in tree.values())} subcategories. Each entry has its own preview and prompt. "
             "Choose the named variant or recommend the simplest fit. Use its letter to find the guide, except c22 and c23 in Design polish. "
             "Look up the title for named effects without a numbered row.", "",
             " · ".join(f"**{key}** [{guide}]({guide}.md)" for key, guide in GUIDES.items())]
    table = ["| Category | Patterns | Subcategories |", "| --- | ---: | --- |"]
    for slug, category in tree.items():
        name = category["name"]
        sections = category["sections"]
        entries = [row for row in rows if row[0] == slug]
        count = sum(len(row[3]) for row in entries)
        url = f"https://tharidul.github.io/kitty-ui-designs/?category={slug}"
        table.append(f"| [{name}]({url}#library) | {count} | "
                     + " · ".join(f"[{label}]({url}&section={section_slug(label)}#library)"
                                  for label in sections) + " |")
        lines.extend(["", f"## {name}", ""])
        for section in sections:
            lines.extend([f"### {section}", ""])
            for _, area, family, keys in entries:
                if area != section:
                    continue
                suffix = f" · {family}" if family else ""
                lines.extend(f"- {titles[k]} (`{k}`){suffix}" for k in keys)
            lines.append("")
    lines.extend(["## Mobile search tag", "",
                  "Search for `mobile` to find these patterns across categories.", "",
                  tags["mobile"], "", "## Device compatibility", "",
                  f"- **Mobile only** — {tags['mobileOnly']}",
                  f"- **Desktop only** — {tags['desktopOnly']}"])
    return "\n".join(lines) + "\n", "\n".join(table)


def component_prompt(d, rules, checks):
    """Build one prompt for both the browser and offline skill."""
    info, key = d["info"], d["key"]
    nav = d["section"] == "Bottom navigation"
    title = ("Bottom navigation — " if nav else "") + d["title"]
    recipe = d["prompt"].split("\n\n", 1)[1].strip()
    parts = [rules["opening"].format(title=title), recipe, info["Layout"]]
    if "control" in d:
        control = d["control"]
        parts.insert(1, f'Use “{control["label"]}” as the default label. Render the control alone.')
    if d.get("panel"):
        parts.append(rules["foundation"])
    if "UX principle" in info:
        parts.append(info["UX principle"])
    if nav:
        parts.extend([rules["create" if key == "p14" else "destinations"], " ".join(checks)])
    if info["Check"] not in recipe:
        parts.append(rules["check"] + info["Check"])
    parts.extend([rules["completion"], rules["projectDesign"]])
    return "\n\n".join(parts)


def prompt_text(d):
    rules = read("promptDefaults")
    if d["category"] == "components":
        return component_prompt(d, rules, read("navChecks"))
    return "\n\n".join([d["title"], rules["intent"][d["category"]],
                          d["prompt"].split("\n\n", 1)[1].strip(),
                          d["info"]["Check"], rules["projectDesign"]])


def application_prompts():
    """Keep each non-component gallery prompt addressable by stable ID."""
    records, tree, _ = load()
    by_key = {d["key"]: d for d in records}
    lines = ["# Gallery prompts", "",
             "Return the text under the matching ID for a prompt lookup. For component IDs use the component recipes instead.", ""]
    previous = None
    for slug, _, _, keys in groups(tree):
        if slug == "components":
            continue
        if slug != previous:
            lines.extend(["## " + tree[slug]["name"], ""])
            previous = slug
        for key in keys:
            d = by_key[key]
            lines.extend([f"### {key}", "", prompt_text(d), ""])
    return "\n".join(lines)


def component_recipes():
    records, tree, _ = load()
    by_key = {d["key"]: d for d in records}
    lines = ["## Component recipes", "",
             "Find the heading by ID or title. For a prompt request return only the text below the command line up to the next heading.", ""]
    for slug, section, family, keys in groups(tree):
        if slug != "components":
            continue
        for key in keys:
            d = by_key[key]
            title = (family + " — " if family else "") + d["title"]
            lines.extend([f"### {title} (`{key}`)", "",
                          f"`$kitty-components build {key}` · `/kitty-components build {key}`", "",
                          prompt_text(d), ""])
    return "\n".join(lines)


def web_catalog():
    records, tree, tags = load()
    cards = []
    for d in records:
        card = {k: v for k, v in d.items() if k not in {
            "order", "category", "family", "group", "instructions", "instructionField", "panel"}}
        card["prompt"] = prompt_text(d)
        cards.append(card)
    html = (ROOT / "index.html").read_text(encoding="utf8")
    for name, value in [("data", cards), ("tree", tree), ("catalogTags", tags),
                        ("navChecks", read("navChecks")), ("buttonStyle", read("buttonStyle"))]:
        start = html.index(f"const {name} = ") + len(f"const {name} = ")
        _, size = json.JSONDecoder().raw_decode(html[start:])
        if name == "data":
            raw = "[\n  " + ",\n  ".join(json.dumps(c, ensure_ascii=False) for c in cards) + "\n]"
        else:
            raw = json.dumps(value, ensure_ascii=False, indent=2)
        html = html[:start] + raw.replace("<", "\\u003c") + html[start + size:]
    return html


def outputs():
    index, table = generate()
    yield ROOT / "index.html", web_catalog()
    core = INDEX.parents[1] / "SKILL.md"
    text = core.read_text(encoding="utf8")
    start = text.index("<!-- project-design -->") + len("<!-- project-design -->")
    end = text.index("<!-- /project-design -->", start)
    yield core, text[:start] + "\n" + read("promptDefaults")["projectDesign"] + "\n" + text[end:]
    yield INDEX, index
    yield INDEX.with_name("prompts.md"), application_prompts()
    laws = INDEX.with_name("ux-laws.md")
    records, _, _ = load()
    rows = {}
    for law in records:
        if law["i"] != 0:
            continue
        info = law["info"]
        number = law["key"][1:]
        cells = [number, "**" + law["title"] + "**", info["Main idea"],
                 info["When it helps"], law["prompt"].split("\n\n", 1)[1], info["Check"]]
        rows["| " + number + " |"] = "| " + " | ".join(cells) + " |"
    lines = laws.read_text(encoding="utf8").splitlines()
    for i, line in enumerate(lines):
        key = line.partition(" |")[0] + " |"
        if key in rows:
            lines[i] = rows.pop(key)
    if rows:
        raise ValueError(f"Missing UX law table rows: {list(rows)}")
    yield laws, "\n".join(lines) + "\n"
    guide = INDEX.with_name("components.md")
    intro = guide.read_text(encoding="utf8").split("## Component recipes", 1)[0]
    yield guide, intro.rstrip() + "\n\n" + component_recipes()
    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf8")
    start = readme.index("<!-- catalog -->") + len("<!-- catalog -->")
    end = readme.index("<!-- /catalog -->", start)
    yield path, readme[:start] + "\n" + table + "\n" + readme[end:]


def stale_files():
    return [str(path.relative_to(ROOT)) for path, content in outputs()
            if not path.is_file() or path.read_text(encoding="utf8") != content]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on stale files without writing")
    args = parser.parse_args()
    if args.check:
        stale = stale_files()
        if stale:
            raise SystemExit("Regenerate with python3 scripts/catalog.py: " + ", ".join(stale))
    else:
        for path, content in list(outputs()):
            if not path.is_file() or path.read_text(encoding="utf8") != content:
                path.write_text(content, encoding="utf8")
