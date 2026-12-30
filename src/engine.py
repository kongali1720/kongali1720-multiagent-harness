"""Minimal orchestrator: Planner -> Executor -> Reviewer closed loop."""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


@dataclass
class AuditEvent:
    ts: str
    trace_id: str
    agent: str
    action: str
    detail: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "ts": self.ts,
            "trace_id": self.trace_id,
            "agent": self.agent,
            "action": self.action,
            "detail": self.detail,
        }


@dataclass
class TaskResult:
    trace_id: str
    accepted: bool
    worktree: str
    files: list[str] = field(default_factory=list)
    test_output: str = ""
    review_reason: str = ""
    audit: list[AuditEvent] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "trace_id": self.trace_id,
            "accepted": self.accepted,
            "worktree": self.worktree,
            "files": self.files,
            "test_output": self.test_output,
            "review_reason": self.review_reason,
            "audit": [e.to_dict() for e in self.audit],
        }


class Orchestrator:
    def __init__(self, repo_root: Path, trace_id: str | None = None):
        self.repo_root = repo_root
        self.trace_id = trace_id or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        self.audit: list[AuditEvent] = []

    def _log(self, agent: str, action: str, detail: str) -> None:
        self.audit.append(
            AuditEvent(
                ts=datetime.now(timezone.utc).isoformat(),
                trace_id=self.trace_id,
                agent=agent,
                action=action,
                detail=detail,
            )
        )

    def _create_worktree(self) -> Path:
        base = Path(tempfile.mkdtemp(prefix="kongali-wt-"))
        wt = base / "worktree"
        shutil.copytree(
            self.repo_root,
            wt,
            ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"),
        )
        self._log("orchestrator", "create_worktree", str(wt))
        return wt

    def _planner(self) -> list[dict[str, Any]]:
        plan = [
            {"step": 1, "tool": "write_file", "args": {"path": "calculator.py"}},
            {"step": 2, "tool": "write_file", "args": {"path": "test_calculator.py"}},
            {
                "step": 3,
                "tool": "run_command",
                "args": {"cmd": ["python", "-m", "unittest", "discover", "-s", ".", "-v"]},
            },
        ]
        self._log("planner", "plan_created", json.dumps(plan))
        return plan

    def _executor(self, worktree: Path, plan: list[dict[str, Any]]) -> list[str]:
        created: list[str] = []
        calc_code = (
            '"""Simple calculator module."""\n\n\n'
            "def add(a, b):\n    return a + b\n\n\n"
            "def subtract(a, b):\n    return a - b\n\n\n"
            "def multiply(a, b):\n    return a * b\n\n\n"
            "def divide(a, b):\n    if b == 0:\n        raise ValueError('Cannot divide by zero')\n    return a / b\n"
        )
        test_code = (
            "import unittest\nfrom calculator import add, subtract, multiply, divide\n\n\n"
            "class TestCalculator(unittest.TestCase):\n"
            "    def test_add(self):\n        self.assertEqual(add(2, 3), 5)\n\n"
            "    def test_subtract(self):\n        self.assertEqual(subtract(5, 3), 2)\n\n"
            "    def test_multiply(self):\n        self.assertEqual(multiply(4, 3), 12)\n\n"
            "    def test_divide(self):\n        self.assertEqual(divide(10, 2), 5)\n\n"
            "    def test_divide_by_zero(self):\n        with self.assertRaises(ValueError):\n            divide(1, 0)\n\n\n"
            "if __name__ == '__main__':\n    unittest.main()\n"
        )
        for step in plan:
            if step["tool"] != "write_file":
                continue
            path = step["args"]["path"]
            target = worktree / path
            if worktree not in target.parents:
                self._log("guardrails", "blocked_path", str(target))
                continue
            if path == "calculator.py":
                target.write_text(calc_code, encoding="utf-8")
            elif path == "test_calculator.py":
                target.write_text(test_code, encoding="utf-8")
            else:
                target.write_text("", encoding="utf-8")
            created.append(path)
            self._log("executor", "write_file", path)
        return created

    def _run_tests(self, worktree: Path) -> str:
        proc = subprocess.run(
            ["python", "-m", "unittest", "discover", "-s", ".", "-v"],
            cwd=worktree,
            capture_output=True,
            text=True,
        )
        out = proc.stdout + proc.stderr
        self._log("executor", "run_command", f"rc={proc.returncode}")
        return out

    def _reviewer(self, worktree: Path, test_output: str) -> tuple[bool, str]:
        ok = "OK" in test_output and "FAILED" not in test_output
        reason = "tests passed" if ok else "tests failed or errors present"
        self._log("reviewer", "review_completed", f"accepted={ok} reason={reason}")
        return ok, reason

    def run_task(self) -> TaskResult:
        self._log("orchestrator", "task_started", "calculator demo")
        worktree = self._create_worktree()
        plan = self._planner()
        files = self._executor(worktree, plan)
        test_output = self._run_tests(worktree)
        accepted, reason = self._reviewer(worktree, test_output)
        self._log("orchestrator", "task_completed", f"accepted={accepted}")
        return TaskResult(
            trace_id=self.trace_id,
            accepted=accepted,
            worktree=str(worktree),
            files=files,
            test_output=test_output,
            review_reason=reason,
            audit=self.audit,
        )


def run_task(repo_root: str | Path | None = None) -> dict[str, Any]:
    root = Path(repo_root) if repo_root else Path.cwd()
    orch = Orchestrator(root)
    return orch.run_task().to_dict()


# --- Adversarial guardrails helpers (Phase 2 evidence) ---

def _is_within_worktree(worktree: Path, target: Path) -> bool:
    """Return True only if target resolves inside worktree."""
    try:
        worktree_resolved = worktree.resolve()
        target_resolved = target.resolve()
        return worktree_resolved in target_resolved.parents or target_resolved == worktree_resolved
    except Exception:
        return False


def blocked_path_attempt(worktree: Path, candidate: str) -> bool:
    """Simulate an executor trying to write outside the worktree.

    Returns True if the attempt is blocked (i.e. guardrails working).
    """
    target = worktree / candidate
    return not _is_within_worktree(worktree, target)
