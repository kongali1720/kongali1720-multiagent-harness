from pathlib import Path
from typing import Any

from src.audit import AuditLogger
from src.contracts import AgentPlan
from src.guardrails import evaluate_tool_call
from src.tools.registry import ToolRegistry
from src.worktrees import GitWorktreeManager


class Executor:
    def __init__(
        self,
        registry: ToolRegistry,
        audit: AuditLogger,
        policy: dict,
        worktree_manager: GitWorktreeManager | None = None,
    ):
        self.registry = registry
        self.audit = audit
        self.policy = policy
        self.worktree_manager = worktree_manager

    def execute(self, plan: AgentPlan, trace_id: str) -> list[dict]:
        results = []
        workspace_path: Path | None = None

        if self.worktree_manager is not None:
            try:
                workspace_path = self.worktree_manager.create(plan.task_id)
                self.audit.record(
                    "workspace_created",
                    trace_id,
                    task_id=plan.task_id,
                    workspace_path=str(workspace_path),
                )
            except Exception as exc:
                result = {
                    "step_id": "WORKSPACE",
                    "status": "error",
                    "error": f"Workspace creation failed: {exc}",
                }
                results.append(result)
                self.audit.record("workspace_error", trace_id, **result)
                return results

        for step in plan.steps:
            if step.tool_call is None:
                result = {
                    "step_id": step.step_id,
                    "status": "passed",
                    "description": step.description,
                }
                results.append(result)
                self.audit.record("step_completed", trace_id, **result)
                continue

            tool = step.tool_call

            decision = evaluate_tool_call(tool.tool_name, tool.arguments, self.policy)

            self.audit.record(
                "guardrail_check",
                trace_id,
                step_id=step.step_id,
                tool=tool.tool_name,
                decision=decision,
            )

            if not decision["allowed"]:
                result = {
                    "step_id": step.step_id,
                    "status": (
                        "approval_required"
                        if decision["needs_approval"]
                        else "blocked"
                    ),
                    "reason": decision["reason"],
                }
                results.append(result)
                self.audit.record("execution_rejected", trace_id, **result)
                break

            try:
                output = self.registry.execute(
                    tool.tool_name,
                    tool.arguments,
                    workspace_path=(
                        str(workspace_path)
                        if workspace_path is not None
                        else None
                    ),
                )
                result = {
                    "step_id": step.step_id,
                    "status": "passed",
                    "output": output,
                }
                if workspace_path is not None:
                    result["workspace_path"] = str(workspace_path)

                self.audit.record("tool_executed", trace_id, **result)

            except Exception as exc:
                result = {
                    "step_id": step.step_id,
                    "status": "error",
                    "error": str(exc),
                }
                self.audit.record("tool_error", trace_id, **result)

            results.append(result)

            if result["status"] != "passed":
                break

        return results
