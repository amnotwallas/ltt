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
        self.run_ltt("finish", ok=False)
        self.run_ltt("finish", "--help-used", "no", "--reason", "Guardo el índice más reciente de cada valor.")
        self.assertIn("sin ayuda (autorreporte)", self.run_ltt())
        self.assertFalse((self.root / ".ltt" / "transfer.py").exists())
        self.assertIn("más reciente", (self.root / ".ltt" / "progress.json").read_text())

    def test_help_is_not_independent_evidence(self):
        self.advance()
        self.solve("independent")
        out = self.run_ltt("finish", "--help-used", "yes", "--reason", "Usé una explicación.")
        self.assertIn("con ayuda", out)
        self.assertNotIn("sin ayuda (autorreporte)", self.run_ltt())

    def test_assisted_attempt_unlocks_a_fresh_variant_and_keeps_history(self):
        self.advance()
        self.assertFalse((self.root / ".ltt" / "transfer.py").exists())
        self.solve("independent")
        self.run_ltt("finish", "--help-used", "yes", "--reason", "Usé una pista.")
        self.assertIn("Retry Window", self.run_ltt())
        self.assertIn("Usé una pista.", (self.root / ".ltt" / "progress.json").read_text())
        self.assertIn("El intento sigue abierto.", self.run_ltt(
            "finish", "--help-used", "no", "--reason", "Todavía no lo resolví.", ok=False
        ))
        self.assertIn("Retry Window", self.run_ltt())
        self.solve("transfer")
        self.run_ltt("finish", "--help-used", "no", "--reason", "Comparé los tiempos por origen.")
        self.assertIn("sin ayuda (autorreporte)", self.run_ltt())
        state = (self.root / ".ltt" / "progress.json").read_text()
        self.assertIn('"transfer"', state)
        self.assertIn("Usé una pista.", state)

    def test_second_assisted_attempt_leaves_verification_pending(self):
        self.advance()
        self.solve("independent")
        self.run_ltt("finish", "--help-used", "yes", "--reason", "Pedí una pista.")
        self.run_ltt()
        self.solve("transfer")
        self.run_ltt("finish", "--help-used", "yes", "--reason", "Vi el ejemplo resuelto.")
        self.assertIn("Validación independiente pendiente", self.run_ltt())

    def test_existing_assisted_progress_opens_the_new_variant(self):
        state = self.root / ".ltt" / "progress.json"
        state.parent.mkdir()
        before = ('{"guided": {"tests_passed": true, "help_used": true, "reason": ""}, '
                  '"independent": {"tests_passed": true, "help_used": true, "reason": "Una pista"}}')
        state.write_text(before)
        self.assertIn("Retry Window", self.run_ltt())
        self.assertEqual(state.read_text(), before)

    def test_independent_check_runs_without_reflection_and_never_advances(self):
        self.advance()
        self.run_ltt()
        state = self.root / ".ltt" / "progress.json"
        before = state.read_text()
        self.assertIn("El intento sigue abierto.", self.run_ltt("check", ok=False))
        self.solve("independent")
        out = self.run_ltt("check")
        self.assertIn("7 cases passed", out)
        self.assertIn("finish", out)
        self.assertEqual(state.read_text(), before)
        self.assertIn("Nearby Echo", self.run_ltt())

        # Finishing tests the current code, not a cached previous pass.
        (self.root / ".ltt" / "independent.py").write_text(
            "def nearby_echo(values, limit): return False\n"
        )
        self.run_ltt("finish", "--help-used", "no", "--reason", "Mi enfoque.", ok=False)
        self.assertEqual(state.read_text(), before)
        self.assertIn("Nearby Echo", self.run_ltt())
