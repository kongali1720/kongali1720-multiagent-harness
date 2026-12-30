import unittest
from pathlib import Path

from src.engine import Orchestrator


class TestExecutorGuardrailIntegration(unittest.TestCase):
    def test_executor_blocks_escape_path(self):
        orch = Orchestrator(Path(__file__).resolve().parents[1])
        worktree = orch._create_worktree()
        plan = [
            {"step": 1, "tool": "write_file", "args": {"path": "../escape.txt"}},
            {"step": 2, "tool": "write_file", "args": {"path": "safe.txt"}},
        ]
        files = orch._executor(worktree, plan)
        self.assertIn("safe.txt", files)
        self.assertNotIn("../escape.txt", files)
        blocked_events = [e for e in orch.audit if e.action == "blocked_path"]
        self.assertGreaterEqual(len(blocked_events), 1)
        self.assertFalse((worktree.parent / "escape.txt").exists())


if __name__ == "__main__":
    unittest.main()
