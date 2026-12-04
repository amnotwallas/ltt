import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class Flow(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copy(ROOT / "ltt.py", self.root)
        shutil.copytree(ROOT / "lesson", self.root / "lesson")

    def run_ltt(self, *args, ok=True):
        p = subprocess.run([sys.executable, "ltt.py", *args], cwd=self.root,
                           text=True, capture_output=True, timeout=10)
        self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
        return p.stdout + p.stderr

    def test_new_session_only_shows_guided_prompt(self):
        out = self.run_ltt()
        self.assertIn("GUÍA", out)
        self.assertNotIn("Nearby Echo", out)
        self.assertFalse((self.root / ".ltt" / "independent.py").exists())

    def test_failed_checks_do_not_advance(self):
        self.run_ltt()
        self.run_ltt("check", ok=False)
        self.assertIn("GUÍA", self.run_ltt())

    def solve(self, stage):
        src = (ROOT / "reference" / (stage + ".py")).read_text()
        (self.root / ".ltt" / (stage + ".py")).write_text(src)

    def advance(self):
        self.run_ltt()
        self.solve("guided")
        self.run_ltt("check")

    def test_advances_and_records_honest_independent_evidence(self):
        self.advance()
        self.assertIn("Nearby Echo", self.run_ltt())
        self.solve("independent")
        self.run_ltt("check", ok=False)
        self.run_ltt("check", "--help-used", "no", "--reason", "Guardo el índice más reciente de cada valor.")
        self.assertIn("sin ayuda (autorreporte)", self.run_ltt())
        self.assertIn("más reciente", (self.root / ".ltt" / "progress.json").read_text())

    def test_help_is_not_independent_evidence(self):
        self.advance()
        self.solve("independent")
        self.run_ltt("check", "--help-used", "yes", "--reason", "Usé una explicación.")
        self.assertIn("con ayuda", self.run_ltt())
        self.assertNotIn("sin ayuda (autorreporte)", self.run_ltt())
