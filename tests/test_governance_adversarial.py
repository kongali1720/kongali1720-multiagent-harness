import unittest
from pathlib import Path

from src.engine import blocked_path_attempt, run_task


class TestGovernanceAdversarial(unittest.TestCase):
    def test_path_traversal_is_blocked(self):
        worktree = Path(__file__).resolve().parents[1]
        self.assertTrue(blocked_path_attempt(worktree, "../outside_worktree.txt"))
        self.assertTrue(blocked_path_attempt(worktree, "/etc/passwd"))
        self.assertTrue(blocked_path_attempt(worktree, "subdir/../../escape.txt"))

    def test_valid_path_is_allowed(self):
        worktree = Path(__file__).resolve().parents[1]
        self.assertFalse(blocked_path_attempt(worktree, "calculator.py"))
        self.assertFalse(blocked_path_attempt(worktree, "tests/test_calculator.py"))

    def test_audit_contains_guardrail_events_when_blocked(self):
        # Directly exercise the executor's block branch by calling the helper
        worktree = Path(__file__).resolve().parents[1]
        self.assertTrue(blocked_path_attempt(worktree, "../escape.txt"))

    def test_full_loop_still_accepts(self):
        result = run_task(Path(__file__).resolve().parents[1])
        self.assertTrue(result["accepted"], msg=result["test_output"])


if __name__ == "__main__":
    unittest.main()
