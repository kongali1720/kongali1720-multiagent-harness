from uuid import uuid4
from src.contracts import AgentPlan, AgentStep, ToolCall

class Planner:
    """Creates a deterministic, auditable execution plan."""

    def create_plan(self, objective: str) -> AgentPlan:
        objective = objective.strip()
        if not objective:
            raise ValueError("Objective cannot be empty")

        return AgentPlan(
            task_id=str(uuid4()),
            objective=objective,
            steps=[
                AgentStep(
                    step_id="STEP-001",
                    description="Validate task objective",
                ),
                AgentStep(
                    step_id="STEP-002",
                    description="Execute registered analysis tool",
                    tool_call=ToolCall(
                        tool_name="inspect_task",
                        arguments={"objective": objective},
                    ),
                ),
                AgentStep(
                    step_id="STEP-003",
                    description="Review execution evidence",
                ),
            ],
        )
