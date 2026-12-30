import json
from typing import Any

def evaluate_command(command: str, policy: dict) -> dict:
    normalized = " ".join(command.strip().split()).lower()

    for pattern in policy.get("blocked_patterns", []):
        if pattern.lower() in normalized:
            return {
                "allowed": False,
                "needs_approval": False,
                "reason": f"blocked:{pattern}",
            }

    for pattern in policy.get("require_approval_for", []):
        if pattern.lower() in normalized:
            return {
                "allowed": False,
                "needs_approval": True,
                "reason": f"approval_required:{pattern}",
            }

    return {
        "allowed": True,
        "needs_approval": False,
        "reason": "ok",
    }


def evaluate_tool_call(
    tool_name: str,
    arguments: dict[str, Any],
    policy: dict,
) -> dict:
    """Evaluate tool identity and its complete argument payload."""
    if not isinstance(tool_name, str) or not tool_name.strip():
        return {
            "allowed": False,
            "needs_approval": False,
            "reason": "invalid_tool_name",
        }

    if not isinstance(arguments, dict):
        return {
            "allowed": False,
            "needs_approval": False,
            "reason": "invalid_tool_arguments",
        }

    try:
        payload = json.dumps(
            {"tool": tool_name, "arguments": arguments},
            sort_keys=True,
            ensure_ascii=True,
        )
    except (TypeError, ValueError):
        return {
            "allowed": False,
            "needs_approval": False,
            "reason": "non_json_tool_arguments",
        }

    return evaluate_command(payload, policy)
