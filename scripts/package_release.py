"""Build a versioned offline Kitty archive from an explicit file list."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import stat
from zipfile import ZipFile, ZipInfo

if __package__:
    from . import catalog
else:
    import catalog

SOURCE = Path(__file__).resolve().parents[1] / "skills"
COMMANDS = "ux components transitions animations motion mobile polish audit redesign help".split()
NAMES = ["kitty"] + ["kitty-" + command for command in COMMANDS]

# Claude Code accepts this extra field. Keep the shared SKILL.md files portable.
HINTS = {
    "kitty": "[module] [paw|purr|roar] [prompt|apply|build|audit|redesign] [task]",
    "kitty-ux": "[apply|prompt|audit] [pattern ID or name] [flow or form]",
    "kitty-components": "[fix|build|prompt|audit] [component ID or name] [optional target]",
    "kitty-transitions": "[apply|prompt|audit] [pattern ID or name] [control and state change]",
    "kitty-animations": "[apply|prompt|audit] [pattern ID or name] [interaction to animate]",
    "kitty-motion": "[apply|prompt|audit] [pattern ID or name] [page or effect]",
    "kitty-mobile": "[apply|prompt|audit] [pattern ID or name] [screen and mobile issue]",
    "kitty-polish": "[paw|purr|roar] [apply|prompt|audit] [pattern ID or name] [screen]",
    "kitty-audit": "[module] [screen or flow]",
    "kitty-redesign": "[paw|purr|roar] [screen or flow]",
    "kitty-help": "[module]",
}

REFERENCES = (
    "accessibility", "catalog", "components", "design-polish", "mobile-web", "motion-effects",
    "premium-animations", "prompts", "themes", "transitions", "ux-laws",
)


def redirected(path):
    # Windows junctions can redirect writes without being symbolic links.
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISLNK(info.st_mode) or bool(
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


ROOT = SOURCE.parent


def skill_files(name):
    files = [Path("SKILL.md"), Path("agents/openai.yaml"), Path("assets/kitty.svg")]
    if name == "kitty":
        files.extend(Path("references") / (ref + ".md") for ref in REFERENCES)
    return files


def package(version, output, *, claude_code=False):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-z0-9.]+)?", version):
        raise ValueError("Expected a version such as 1.0.0 or 1.0.0-rc.1")
    stale = catalog.stale_files()
    if stale:
        raise ValueError("Regenerate stale outputs: " + ", ".join(stale))
    files = [Path(name) for name in (
        "README.md", "INSTALL.md", "SECURITY.md", "index.html",
        "accessibility.html", "faq.html", "privacy.html", "assets/info.css", "assets/scrollbars.css", "sitemap.xml",
        "assets/kitty.png", "assets/og.png", "assets/paw.svg", "assets/purr.svg", "assets/roar.svg",
        "scripts/package_release.py", "scripts/catalog.py", "tests/test_pack.py",
        "catalog/rules.json", "tests/gallery.cjs", "tests/interactions.cjs", "tests/checkout.html", "MAINTENANCE.md",
    )]
    files.extend(Path("catalog/patterns") / (d["key"] + ".json") for d in catalog.load()[0])
    for name in NAMES:
        files.extend(Path("skills") / name / path for path in skill_files(name))
    for path in files:
        if any(redirected(ROOT / part) for part in (path, *path.parents)):
            raise ValueError(f"Unexpected link in {path}")
    stem = "kitty-ui-designs-" + version + ("-claude-code" if claude_code else "")
    output.mkdir(parents=True, exist_ok=True)
    archive = output / (stem + ".zip")
    with ZipFile(archive, "x") as bundle:
        for path in sorted(files):
            entry = ZipInfo(stem + "/" + path.as_posix())
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            content = (ROOT / path).read_bytes()
            if claude_code and path.name == "SKILL.md":
                header, marker, body = content.partition(b"\n---\n")
                if not marker or b"\nargument-hint:" in header:
                    raise ValueError(f"Unexpected frontmatter in {path}")
                hint = json.dumps(HINTS[path.parent.name]).encode("ascii")
                content = header + b"\nargument-hint: " + hint + marker + body
            bundle.writestr(entry, content)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    with archive.with_suffix(".zip.sha256").open("x", encoding="ascii") as checksum:
        checksum.write(f"{digest}  {archive.name}\n")
    print(digest, archive)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("output", type=Path)
    parser.add_argument("--claude-code", action="store_true",
                        help="Include native argument hints for Claude Code")
    args = parser.parse_args()
    package(args.version, args.output, claude_code=args.claude_code)
