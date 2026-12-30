import tempfile
import unittest
from pathlib import Path

from src.audit import AuditLogger
from src.contracts import AgentPlan, AgentStep, ToolCall
from src.executor import Executor
from src.tools.registry import ToolRegistry


class FakeWorktreeManager:
    def __init__(self, path: str):
        self.path = Path(path)
        self.created = []

    def create(self, task_id: str) -> Path:
        self.created.append(task_id)
        return self.path / task_id


class ExecutorWorktreeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.audit = AuditLogger(str(self.root / "audit.jsonl"))
        self.policy = {
            "blocked_patterns": [],
            "require_approval_for": [],
        }
        self.plan = AgentPlan(
            task_id="task-integration-001",
            objective="test isolated execution",
            steps=[
                AgentStep(
                    step_id="STEP-001",
                    description="run workspace-aware tool",
                    tool_call=ToolCall(
                        tool_name="inspect",
                        arguments={"value": "hello"},
                    ),
                )
            ],
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_executor_passes_workspace_to_compatible_tool(self):
        registry = ToolRegistry()
        registry.register(
            "inspect",
            lambda value, workspace_path: {
                "value": value,
                "workspace": workspace_path,
            },
        )
        manager = FakeWorktreeManager(str(self.root / "worktrees"))
        executor = Executor(registry, self.audit, self.policy, manager)

        results = executor.execute(self.plan, "trace-001")

        self.assertEqual(results[0]["status"], "passed")
        self.assertEqual(
            results[0]["output"]["workspace"],
            str(self.root / "worktrees" / self.plan.task_id),
        )
        self.assertEqual(manager.created, [self.plan.task_id])

    def test_legacy_tool_remains_compatible(self):
        registry = ToolRegistry()
        registry.register("inspect", lambda value: value.upper())
        manager = FakeWorktreeManager(str(self.root / "worktrees"))
        executor = Executor(registry, self.audit, self.policy, manager)

        results = executor.execute(self.plan, "trace-002")

        self.assertEqual(results[0]["status"], "passed")
        self.assertEqual(results[0]["output"], "HELLO")
        self.assertIn("workspace_path", results[0])

    def test_executor_without_manager_remains_compatible(self):
        registry = ToolRegistry()
        registry.register("inspect", lambda value: value.upper())
        executor = Executor(registry, self.audit, self.policy)

        results = executor.execute(self.plan, "trace-003")

        self.assertEqual(results[0]["status"], "passed")
        self.assertNotIn("workspace_path", results[0])

    def test_workspace_creation_failure_stops_execution(self):
        class BrokenManager:
            def create(self, task_id):
                raise RuntimeError("simulated failure")

        registry = ToolRegistry()
        registry.register("inspect", lambda value: value)
        executor = Executor(
            registry, self.audit, self.policy, BrokenManager()
        )

        results = executor.execute(self.plan, "trace-004")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["status"], "error")
        self.assertIn("Workspace creation failed", results[0]["error"])

    def test_tool_cannot_override_workspace_path(self):
        registry = ToolRegistry()
        registry.register(
            "inspect",
            lambda value, workspace_path: value,
        )
        with self.assertRaises(ValueError):
            registry.execute(
                "inspect",
                {"value": "hello", "workspace_path": "/tmp/forged"},
                workspace_path="/tmp/real",
            )


    def test_executor_blocks_dangerous_tool_arguments(self):
        invoked = []
        registry = ToolRegistry()
        registry.register(
            "inspect",
            lambda command: invoked.append(command),
        )
        manager = FakeWorktreeManager(str(self.root / "worktrees"))
        policy = {
            "blocked_patterns": ["rm -rf"],
            "require_approval_for": [],
        }
        executor = Executor(registry, self.audit, policy, manager)

        self.plan.steps[0].tool_call.arguments = {
            "command": "rm -rf /tmp/important"
        }

        results = executor.execute(self.plan, "trace-guardrail")

        self.assertEqual(results[0]["status"], "blocked")
        self.assertEqual(invoked, [])



if __name__ == "__main__":
    unittest.main()
