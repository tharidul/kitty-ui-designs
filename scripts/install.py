"""Install a single Kitty pack for local Codex, Claude Code and Antigravity."""
import argparse
import os
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parents[1]


def layout(root, personal):
    shared = root / ".agents/skills/kitty"
    claude = root / ".claude/skills/kitty"
    if personal:
        return root / ".gemini/config/skills/kitty", [shared, claude]
    return shared, [claude]


def check_parent(root, dest):
    # Do not follow a redirected parent outside the chosen project or home.
    dest.parent.resolve().relative_to(root)
    for parent in dest.parents:
        if parent == root:
            break
        if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
            raise ValueError(f"Expected a regular directory at {parent}")


def install(root, personal, dry_run):
    root = root.expanduser().resolve(strict=True)
    if not root.is_dir() or root == SOURCE or SOURCE in root.parents:
        raise ValueError("Choose an existing project directory outside the pack.")
    primary, links = layout(root, personal)
    for dest in [primary, *links]:
        check_parent(root, dest)
    files = [Path("SKILL.md"), Path("agents/openai.yaml"), Path("INSTALL.md"),
             Path("scripts/install.py")]
    files += sorted(p.relative_to(SOURCE) for p in (SOURCE / "references").glob("*.md"))
    if len(files) != 11 or any(not (SOURCE / f).is_file() for f in files):
        raise ValueError("Incomplete pack. Extract the entire Kitty archive first.")
    if os.path.lexists(primary):
        if primary.is_symlink() or not primary.is_dir() or any(
            not (primary / f).is_file() or (primary / f).is_symlink()
            or (primary / f).read_bytes() != (SOURCE / f).read_bytes() for f in files
        ):
            raise ValueError(f"Different installation at {primary}. No files overwritten.")
    missing = []
    for link in links:
        if not os.path.lexists(link):
            missing.append(link)
        elif not link.is_symlink() or link.resolve() != primary:
            raise ValueError(f"Existing entry at {link}. No files overwritten.")
    print("Shared pack:", primary)
    for link in links:
        print("Directory link:", link, "->", primary)
    if dry_run:
        return
    created_links = []
    created_pack = False
    try:
        if not primary.exists():
            primary.mkdir(parents=True)
            created_pack = True
            for f in files:
                (primary / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(SOURCE / f, primary / f)
        for link in missing:
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(os.path.relpath(primary, link.parent), target_is_directory=True)
            created_links.append(link)
        for dest in [primary, *links]:
            if not (dest / "SKILL.md").samefile(primary / "SKILL.md"):
                raise ValueError(f"Could not verify {dest}")
    except (OSError, ValueError):
        for link in reversed(created_links):
            link.unlink()
        if created_pack:
            shutil.rmtree(primary)
        raise
    print("Verified one shared Kitty installation.")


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
