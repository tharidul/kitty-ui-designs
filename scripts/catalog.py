"""Generate the skill index, component recipes and README table from the gallery."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "skills/kitty/references/catalog.md"
GUIDES = dict(u="ux-laws", c="components", t="transitions", a="premium-animations",
              m="motion-effects", p="mobile-web", q="design-polish", s="themes")


def read(name):
    html = (ROOT / "index.html").read_text(encoding="utf8")

    return json.JSONDecoder().raw_decode(html.split(f"const {name} = ", 1)[1])[0]


def load():
    return read("data"), read("tree"), read("catalogTags")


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
    """Mirror promptText for the plain Markdown copy distributed to skill hosts."""
    info, key = d["info"], d["key"]
    nav = d["section"] == "Bottom navigation"
    title = ("Bottom navigation — " if nav else "") + d["title"]
    recipe = d["prompt"].split("\n\n", 1)[1].strip()
    parts = [rules["opening"].format(title=title), recipe, info["Layout"]]
    if key.startswith("c") and int(key[1:]) >= 32:
        parts.append(rules["foundation"])
    if "UX principle" in info:
        parts.append(info["UX principle"])
    if nav:
        parts.extend([rules["create" if key == "p14" else "destinations"], " ".join(checks)])
    if info["Check"] not in recipe:
        parts.append(rules["check"] + info["Check"])
    parts.extend([rules["completion"], rules["projectDesign"]])
    return "\n\n".join(parts)


def application_prompts():
    """Keep each non-component gallery prompt addressable by stable ID."""
    records, tree, _ = load()
    rules = read("promptDefaults")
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
            title, body = d["prompt"].split("\n\n", 1)
            lines.extend([f"### {key}", "", title, "", rules["intent"][slug], "",
                          body.strip(), "", d["info"]["Check"], "", rules["projectDesign"], ""])
    return "\n".join(lines)


def component_recipes():
    records, tree, _ = load()
    rules, checks = read("promptDefaults"), read("navChecks")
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
                          component_prompt(d, rules, checks), ""])
    return "\n".join(lines)


if __name__ == "__main__":
    core = INDEX.parents[1] / "SKILL.md"
    text = core.read_text(encoding="utf8")
    start = text.index("<!-- project-design -->") + len("<!-- project-design -->")
    end = text.index("<!-- /project-design -->", start)
    rule = read("promptDefaults")["projectDesign"]
    core.write_text(text[:start] + "\n" + rule + "\n" + text[end:], encoding="utf8")
    index, table = generate()
    INDEX.write_text(index, encoding="utf8")
    INDEX.with_name("prompts.md").write_text(application_prompts(), encoding="utf8")
    guide = INDEX.with_name("components.md")
    intro = guide.read_text(encoding="utf8").split("## Component recipes", 1)[0]
    guide.write_text(intro.rstrip() + "\n\n" + component_recipes(), encoding="utf8")
    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf8")
    start = readme.index("<!-- catalog -->") + len("<!-- catalog -->")
    end = readme.index("<!-- /catalog -->", start)
    path.write_text(readme[:start] + "\n" + table + "\n" + readme[end:], encoding="utf8")
