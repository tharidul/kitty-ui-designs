"""Install Kitty and its shortcuts for Codex, Claude Code and Antigravity."""
import argparse
import os
from pathlib import Path
import stat
import sys

SOURCE = Path(__file__).resolve().parents[1] / "skills"
COMMANDS = "ux components transitions animations motion mobile polish audit redesign help".split()
NAMES = ["kitty"] + ["kitty-" + command for command in COMMANDS]


REFERENCES = (
    "components", "design-polish", "mobile-web", "motion-effects",
    "premium-animations", "transitions", "ux-laws",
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


def check_parent(root, dest):
    if root not in dest.parents:
        raise ValueError(f"Path outside installation root: {dest}")
    for parent in dest.parents:
        if parent == root:
            break
        if redirected(parent) or (parent.exists() and not parent.is_dir()):
            raise ValueError(f"Expected a regular directory at {parent}")


def skill_files(name):
    files = [Path("SKILL.md"), Path("agents/openai.yaml")]
    if name == "kitty":
        files.extend(Path("references") / (ref + ".md") for ref in REFERENCES)
    for path in files:
        src = SOURCE / name / path
        check_parent(SOURCE.parent, src)
        if redirected(src) or not src.is_file():
            raise ValueError(f"Missing or invalid source file {src}")
    return files


def install(root, personal, dry_run):
    root = root.expanduser().resolve(strict=True)
    if not root.is_dir() or root == SOURCE or SOURCE in root.parents:
        raise ValueError("Choose an existing directory outside the skills folder.")
    shared = root / ".agents/skills"
    gemini = root / ".gemini/config/skills"
    claude = root / ".claude/skills"
    # Preserve the previous Python installer's personal layout if present.
    legacy = personal and (shared / "kitty").is_symlink() and (
        shared / "kitty").resolve() == gemini / "kitty"
    primary = gemini if legacy else shared
    aliases = [claude]
    if personal:
        aliases.append(shared if legacy else gemini)

    copies, links = [], []
    for name in NAMES:
        target = primary / name
        check_parent(root, target)
        files = skill_files(name)
        if os.path.lexists(target):
            if redirected(target) or not target.is_dir():
                raise ValueError(f"Unexpected entry at {target}")
            for path in files:
                dest = target / path
                check_parent(root, dest)
                if redirected(dest) or not dest.is_file() or (
                    dest.read_bytes() != (SOURCE / name / path).read_bytes()
                ):
                    raise ValueError(f"Different file at {dest}. No files overwritten.")
        else:
            copies.append((target, files))
        for folder in aliases:
            link = folder / name
            check_parent(root, link)
            if not os.path.lexists(link):
                links.append((link, target))
            elif not link.is_symlink() or link.resolve() != target:
                raise ValueError(f"Existing entry at {link}. No files overwritten.")

    print("Shared skills:", primary)
    for folder in aliases:
        print("Linked from:", folder)
    print(f"New skill folders: {len(copies)}. New directory links: {len(links)}.")
    if dry_run:
        return

    created_links, created_dirs, created_files = [], [], []

    def ensure_parents(path):
        check_parent(root, path)
        for parent in reversed(path.relative_to(root).parents):
            folder = root / parent
            if not folder.exists():
                folder.mkdir()
                created_dirs.append(folder)
            if redirected(folder) or not folder.is_dir():
                raise ValueError(f"Unsafe directory: {folder}")

    try:
        for target, files in copies:
            ensure_parents(target)
            target.mkdir()
            created_dirs.append(target)
            for path in files:
                dest = target / path
                ensure_parents(dest)
                source = SOURCE / target.name / path
                with dest.open("xb") as output:
                    created_files.append(dest)
                    output.write(source.read_bytes())
        for link, target in links:
            ensure_parents(link)
            link.symlink_to(os.path.relpath(target, link.parent), target_is_directory=True)
            created_links.append(link)
        for folder in [primary, *aliases]:
            for name in NAMES:
                entry = folder / name / "SKILL.md"
                if not entry.samefile(primary / name / "SKILL.md"):
                    raise ValueError(f"Could not verify {entry}")
    except (OSError, ValueError, RuntimeError):
        for link in reversed(created_links):
            link.unlink(missing_ok=True)
        for dest in reversed(created_files):
            dest.unlink(missing_ok=True)
        for directory in reversed(created_dirs):
            try:
                directory.rmdir()
            except OSError:
                # Preserve unrelated files created during installation.
                print(f"Left directory in place: {directory}", file=sys.stderr)
        raise
    print("Verified Kitty and ten shortcuts sharing one knowledge base.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, help="Existing project root")
    scope.add_argument("--user", action="store_true", help="All local projects for this user")
    parser.add_argument("--dry-run", action="store_true", help="Preview paths without writing")
    args = parser.parse_args()
    try:
        install(Path.home() if args.user else args.project, args.user, args.dry_run)
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"Kitty installation stopped: {error}")
