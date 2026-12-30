import json
import tempfile
import unittest
from pathlib import Path

from src.audit import AuditLogger
from src.engine import MultiAgentEngine
from src.guardrails import evaluate_command
from src.planner import Planner
from src.reviewer import Reviewer
from src.tools.registry import ToolRegistry

class Phase2Tests(unittest.TestCase):

    def test_planner_creates_steps(self):
        plan = Planner().create_plan("test task")
        self.assertEqual(len(plan.steps), 3)

    def test_registry_rejects_unknown_tool(self):
        registry = ToolRegistry()
        with self.assertRaises(KeyError):
            registry.execute("unknown", {})

    def test_registry_executes_registered_tool(self):
        registry = ToolRegistry()
        registry.register("sum", lambda a, b: a + b)
        self.assertEqual(registry.execute("sum", {"a": 2, "b": 3}), 5)

    def test_blocked_command(self):
        policy = {"blocked_patterns": ["mkfs"]}
        result = evaluate_command("mkfs /dev/sda", policy)
        self.assertFalse(result["allowed"])

    def test_approval_gate(self):
        policy = {"require_approval_for": ["git push"]}
        result = evaluate_command("git push origin main", policy)
        self.assertTrue(result["needs_approval"])

    def test_reviewer_rejects_failed_steps(self):
        result = Reviewer().review([{"status": "error"}])
        self.assertFalse(result["approved"])

    def test_engine_completes_task(self):
        with tempfile.TemporaryDirectory() as temp:
            policy = Path(temp) / "policy.json"
            policy.write_text(json.dumps({
                "blocked_patterns": ["mkfs", "dd if="],
                "require_approval_for": ["git push", "rm -rf"],
            }), encoding="utf-8")

            engine = MultiAgentEngine(str(policy))
            engine.audit = AuditLogger(str(Path(temp) / "audit.jsonl"))
            engine.executor.audit = engine.audit

            result = engine.run("Analyze repository architecture")
            self.assertEqual(result.status, "completed")
            self.assertTrue(result.review["approved"])
            self.assertTrue(Path(temp, "audit.jsonl").exists())

if __name__ == "__main__":
    unittest.main()
