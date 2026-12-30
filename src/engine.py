import json
from pathlib import Path

from src.audit import AuditLogger
from src.contracts import ExecutionResult, new_trace_id
from src.executor import Executor
from src.planner import Planner
from src.reviewer import Reviewer
from src.tools.registry import ToolRegistry

def inspect_task(objective: str) -> dict:
    return {
        "objective": objective,
        "validated": bool(objective.strip()),
        "engine": "kongali1720-multiagent-harness",
    }

class MultiAgentEngine:
    def __init__(self, policy_path: str = "config/policy.json"):
        self.policy = json.loads(
            Path(policy_path).read_text(encoding="utf-8")
        )
        self.audit = AuditLogger()
        self.planner = Planner()
        self.reviewer = Reviewer()

        self.registry = ToolRegistry()
        self.registry.register("inspect_task", inspect_task)

        self.executor = Executor(
            self.registry,
            self.audit,
            self.policy,
        )

    def run(self, objective: str) -> ExecutionResult:
        trace_id = new_trace_id()

        self.audit.record(
            "task_started",
            trace_id,
            objective=objective,
        )

        plan = self.planner.create_plan(objective)

        self.audit.record(
            "plan_created",
            trace_id,
            task_id=plan.task_id,
            steps=len(plan.steps),
        )

        output = self.executor.execute(plan, trace_id)
        review = self.reviewer.review(output)

        status = (
            "completed" if review["approved"]
            else "blocked" if any(
                x["status"] in ("blocked", "approval_required")
                for x in output
            )
            else "failed"
        )

        self.audit.record(
            "task_finished",
            trace_id,
            status=status,
            review=review,
        )

        return ExecutionResult(
            task_id=plan.task_id,
            status=status,
            output=output,
            review=review,
            trace_id=trace_id,
        )
