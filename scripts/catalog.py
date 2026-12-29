"""Generate Kitty's offline skill index and README table from the gallery."""
import json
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


def generate():
    records, tree, tags = load()
    titles = {item["key"]: item["title"] for item in records}
    rows = list(groups(tree))
    ids = [key for *_, keys in rows for key in keys]
    if sorted(ids) != sorted(titles) or len(titles) != len(records):
        raise ValueError("Every pattern needs a unique ID and exactly one place in the tree")
    lines = ["# Kitty pattern catalog", "",
             f"{len(records)} patterns across {len(rows)} cards. A bold family groups alternatives. "
             "Choose the named variant or recommend the simplest fit. Use its letter to find the guide. "
             "Look up the title for named effects without a numbered row.", "",
             " · ".join(f"**{key}** [{guide}]({guide}.md)" for key, guide in GUIDES.items())]
    table = ["| Category | Patterns | Cards | Sections |", "| --- | ---: | ---: | --- |"]
    for slug, category in tree.items():
        name = category["name"]
        sections = category["sections"]
        entries = [row for row in rows if row[0] == slug]
        cards = len(entries)
        count = sum(len(row[3]) for row in entries)
        url = f"https://tharidul.github.io/kitty-ui-designs/?category={slug}#library"
        table.append(f"| [{name}]({url}) | {count} | {cards} | "
                     + " · ".join(sections) + " |")
        lines.extend(["", f"## {name}", ""])
        for section in sections:
            lines.extend([f"### {section}", ""])
            for _, area, family, keys in entries:
                if area != section:
                    continue
                prefix = f"**{family}** — " if family else ""
                lines.append("- " + prefix + " · ".join(f"{titles[k]} (`{k}`)" for k in keys))
            lines.append("")
    lines.extend(["## Mobile search tag", "",
                  "Search for `mobile` to find these patterns across categories.", "",
                  tags["mobile"], "", "## Device compatibility", "",
                  f"- **Mobile only** — {tags['mobileOnly']}",
                  f"- **Desktop only** — {tags['desktopOnly']}"])
    return "\n".join(lines) + "\n", "\n".join(table)


if __name__ == "__main__":
    index, table = generate()
    INDEX.write_text(index, encoding="utf8")
    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf8")
    start = readme.index("<!-- catalog -->") + len("<!-- catalog -->")
    end = readme.index("<!-- /catalog -->", start)
    path.write_text(readme[:start] + "\n" + table + "\n" + readme[end:], encoding="utf8")
