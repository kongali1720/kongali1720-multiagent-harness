"""Safe, explicit Git worktree lifecycle management."""

import re
import subprocess
from pathlib import Path


class WorktreeError(RuntimeError):
    """Raised when a Git worktree operation cannot be completed."""


_TASK_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


class GitWorktreeManager:
    """Create and remove isolated Git worktrees for agent tasks.

    The manager never invokes a shell and never force-removes a worktree.
    Worktrees are created on dedicated branches named ``agent/<task_id>``.
    """

    def __init__(self, repo_path: str | Path,
                 worktree_root: str | Path | None = None):
        requested_repo = Path(repo_path).resolve()

        try:
            result = subprocess.run(
                ["git", "-C", str(requested_repo),
                 "rev-parse", "--show-toplevel"],
                check=True,
                capture_output=True,
                text=True,
                timeout=15,
            )
        except (subprocess.SubprocessError, OSError) as exc:
            raise WorktreeError("Path is not an accessible Git repository") from exc

        self.repo_path = Path(result.stdout.strip()).resolve()

        if worktree_root is None:
            root = self.repo_path.parent / f"{self.repo_path.name}-worktrees"
        else:
            root = Path(worktree_root).resolve()

        if root == self.repo_path or root.is_relative_to(self.repo_path):
            raise WorktreeError("Worktree root must be outside the repository")

        self.worktree_root = root
        self.worktree_root.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _validate_task_id(task_id: str) -> str:
        if (
            not isinstance(task_id, str)
            or not _TASK_ID.fullmatch(task_id)
            or task_id in {".", ".."}
        ):
            raise WorktreeError("Invalid task_id")
        return task_id

    def _git(self, *args: str, timeout: int = 60) -> str:
        try:
            result = subprocess.run(
                ["git", "-C", str(self.repo_path), *args],
                check=True,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as exc:
            detail = exc.stderr.strip() or "Git command failed"
            raise WorktreeError(detail) from exc
        except (subprocess.TimeoutExpired, OSError) as exc:
            raise WorktreeError("Git operation failed or timed out") from exc

    def create(self, task_id: str, base_ref: str = "HEAD") -> Path:
        """Create a dedicated worktree and branch for one task."""
        task_id = self._validate_task_id(task_id)
        destination = self.worktree_root / task_id
        branch = f"agent/{task_id}"

        if destination.exists() or destination.is_symlink():
            raise WorktreeError("Worktree destination already exists")

        commit = self._git(
            "rev-parse", "--verify", "--end-of-options",
            f"{base_ref}^{{commit}}",
        )

        self._git(
            "worktree", "add",
            "-b", branch,
            str(destination),
            commit,
        )
        return destination

    def remove(self, task_id: str) -> None:
        """Remove a managed worktree without force or data destruction."""
        task_id = self._validate_task_id(task_id)
        destination = self.worktree_root / task_id

        if destination.is_symlink():
            raise WorktreeError("Refusing to remove a symbolic link")

        if not destination.exists():
            raise WorktreeError("Managed worktree does not exist")

        registered = self._git("worktree", "list", "--porcelain")
        registered_paths = {
            line.removeprefix("worktree ")
            for line in registered.splitlines()
            if line.startswith("worktree ")
        }

        if str(destination.resolve()) not in registered_paths:
            raise WorktreeError("Path is not a registered Git worktree")

        self._git("worktree", "remove", str(destination))
