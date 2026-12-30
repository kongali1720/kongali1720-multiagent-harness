from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

@dataclass
class ToolCall:
    tool_name: str
    arguments: dict[str, Any] = field(default_factory=dict)

@dataclass
class AgentStep:
    step_id: str
    description: str
    tool_call: ToolCall | None = None

@dataclass
class AgentPlan:
    task_id: str
    objective: str
    steps: list[AgentStep]

@dataclass
class ExecutionResult:
    task_id: str
    status: str
    output: list[dict[str, Any]]
    review: dict[str, Any]
    trace_id: str

def new_trace_id() -> str:
    return str(uuid4())
