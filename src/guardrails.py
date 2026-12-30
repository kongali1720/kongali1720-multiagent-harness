from typing import Iterable
def evaluate_command(command: str, policy: dict) -> dict:
    n = " ".join(command.strip().split()).lower()
    for p in policy.get("blocked_patterns", []):
        if p.lower() in n: return {"allowed": False, "needs_approval": False, "reason": f"blocked:{p}"}
    for a in policy.get("require_approval_for", []):
        if a.lower() in n: return {"allowed": False, "needs_approval": True, "reason": f"approval_required:{a}"}
    return {"allowed": True, "needs_approval": False, "reason": "ok"}
