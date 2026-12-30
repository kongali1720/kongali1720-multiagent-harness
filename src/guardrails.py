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
