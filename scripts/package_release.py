"""Build a versioned offline Kitty archive from an explicit file list."""
import argparse
import hashlib
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo

from install import NAMES, SOURCE, redirected, skill_files

ROOT = SOURCE.parent


def package(version, output):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-z0-9.]+)?", version):
        raise ValueError("Expected a version such as 1.0.0 or 1.0.0-rc.1")
    files = [Path(name) for name in (
        "README.md", "INSTALL.md", "SECURITY.md", "index.html",
        "assets/kitty.png", "assets/paw.svg", "assets/purr.svg", "assets/roar.svg",
        "scripts/install.py", "scripts/package_release.py", "tests/test_install.py",
    )]
    for name in NAMES:
        files.extend(Path("skills") / name / path for path in skill_files(name))
    for path in files:
        if any(redirected(ROOT / part) for part in (path, *path.parents)):
            raise ValueError(f"Unexpected link in {path}")
    stem = "kitty-ui-designs-" + version
    output.mkdir(parents=True, exist_ok=True)
    archive = output / (stem + ".zip")
    with ZipFile(archive, "x") as bundle:
        for path in sorted(files):
            entry = ZipInfo(stem + "/" + path.as_posix())
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, (ROOT / path).read_bytes())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    with archive.with_suffix(".zip.sha256").open("x", encoding="ascii") as checksum:
        checksum.write(f"{digest}  {archive.name}\n")
    print(digest, archive)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    package(args.version, args.output)
