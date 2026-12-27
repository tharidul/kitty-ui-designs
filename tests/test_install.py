import io
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
import re
import shutil
import tempfile
import unittest
from unittest.mock import patch

from scripts import install


class PackTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "project"
        self.root.mkdir()
        self.shared = self.root / ".agents/skills"
        self.claude = self.root / ".claude/skills"
        self.gemini = self.root / ".gemini/config/skills"

    def run_install(self, personal=False, dry=False):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            install.install(self.root, personal, dry)

    def test_all_commands_and_references(self):
        self.assertEqual(len(set(install.NAMES)), 11)
        self.assertEqual(sum(len(install.skill_files(n)) for n in install.NAMES), 29)
        for name in install.NAMES:
            skill = (install.SOURCE / name / "SKILL.md").read_text(encoding="utf8")
            self.assertIn("name: " + name + "\n", skill)
            if name != "kitty":
                self.assertIn("../kitty/SKILL.md", skill)
        refs = install.SOURCE / "kitty/references"
        self.assertEqual(sum(len(re.findall(r"^\| [0-9]+ \|", p.read_text(encoding="utf8"), re.M))
                             for p in refs.glob("*.md")), 117)

    def test_preview(self):
        self.run_install(personal=True, dry=True)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_project_and_repeat(self):
        self.run_install()
        self.run_install()
        self.assertFalse(self.gemini.exists())
        for name in install.NAMES:
            self.assertTrue((self.claude / name).is_symlink())
            for path in install.skill_files(name):
                self.assertEqual((self.claude / name / path).read_bytes(),
                                 (install.SOURCE / name / path).read_bytes())

    def test_personal_and_legacy(self):
        self.run_install(True)
        self.assertTrue((self.gemini / "kitty").is_symlink())
        other = self.base / "legacy"
        shared, gemini = other / ".agents/skills", other / ".gemini/config/skills"
        shared.mkdir(parents=True)
        shutil.copytree(install.SOURCE / "kitty", gemini / "kitty")
        (shared / "kitty").symlink_to(gemini / "kitty", target_is_directory=True)
        self.root = other
        self.run_install(True)
        for name in install.NAMES:
            self.assertTrue((shared / name).samefile(gemini / name))

    def test_conflict_stops_before_copying(self):
        folder = self.shared / "kitty-help"
        folder.mkdir(parents=True)
        target = folder / "SKILL.md"
        target.write_text("keep")
        with self.assertRaises(ValueError):
            self.run_install()
        self.assertEqual(target.read_text(), "keep")
        self.assertFalse((self.shared / "kitty").exists())

    def test_reject_destination_redirect(self):
        outside = self.base / "other"
        outside.mkdir()
        (self.root / ".claude").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            self.run_install()
        self.assertEqual(list(outside.iterdir()), [])
        self.assertFalse(self.shared.exists())

    def test_reject_source_redirect(self):
        src = self.base / "skills"
        src.mkdir()
        (src / "kitty").symlink_to(install.SOURCE / "kitty", target_is_directory=True)
        with patch.object(install, "SOURCE", src), self.assertRaises(ValueError):
            self.run_install()
        self.assertEqual(list(self.root.iterdir()), [])

    def test_rollback_preserves_unrelated_files(self):
        extra = self.shared / "kitty/keep.txt"

        def fail(*args, **kwargs):
            extra.write_text("keep")
            raise OSError("links unavailable")

        with patch.object(Path, "symlink_to", fail), self.assertRaises(OSError):
            self.run_install()
        self.assertEqual(extra.read_text(), "keep")
        self.assertFalse((self.shared / "kitty/SKILL.md").exists())
        self.assertFalse((self.shared / "kitty-help").exists())
