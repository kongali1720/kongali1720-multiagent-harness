import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from src.worktrees import GitWorktreeManager, WorktreeError


@unittest.skipUnless(shutil.which("git"), "Git executable is required")
class GitWorktreeManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.root / "repository"
        self.repo.mkdir()

        subprocess.run(
            ["git", "init", str(self.repo)],
            check=True, capture_output=True,
        )
        subprocess.run(
            ["git", "-C", str(self.repo), "config",
             "user.name", "Test Runner"],
            check=True,
        )
        subprocess.run(
            ["git", "-C", str(self.repo), "config",
             "user.email", "test@example.invalid"],
            check=True,
        )

        (self.repo / "README.md").write_text(
            "# Test repository\n", encoding="utf-8"
        )
        subprocess.run(
            ["git", "-C", str(self.repo), "add", "README.md"],
            check=True,
        )
        subprocess.run(
            ["git", "-C", str(self.repo), "commit", "-m", "initial"],
            check=True, capture_output=True,
        )

        self.manager = GitWorktreeManager(
            self.repo,
            self.root / "isolated-worktrees",
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_create_isolated_worktree_and_branch(self):
        path = self.manager.create("task-001")

        self.assertTrue((path / "README.md").is_file())
        self.assertNotEqual(path.resolve(), self.repo.resolve())

        branch = subprocess.run(
            ["git", "-C", str(path), "branch", "--show-current"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()

        self.assertEqual(branch, "agent/task-001")

    def test_remove_registered_worktree(self):
        path = self.manager.create("task-002")
        self.manager.remove("task-002")
        self.assertFalse(path.exists())

    def test_reject_path_traversal_task_id(self):
        with self.assertRaises(WorktreeError):
            self.manager.create("../outside")

    def test_reject_invalid_base_ref(self):
        with self.assertRaises(WorktreeError):
            self.manager.create("task-003", "missing-ref")

    def test_reject_duplicate_destination(self):
        self.manager.create("task-004")
        with self.assertRaises(WorktreeError):
            self.manager.create("task-004")

    def test_worktree_root_cannot_be_inside_repository(self):
        with self.assertRaises(WorktreeError):
            GitWorktreeManager(
                self.repo,
                self.repo / "unsafe-worktrees",
            )


if __name__ == "__main__":
    unittest.main()
