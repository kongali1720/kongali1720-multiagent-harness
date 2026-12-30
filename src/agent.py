import json, uuid
from pathlib import Path
from src.guardrails import evaluate_command
POLICY_PATH = Path("config/policy.json")
def load_policy(path: Path = POLICY_PATH) -> dict: return json.loads(path.read_text(encoding="utf-8"))
def main() -> None:
    policy = load_policy()
    print(f"[kongali1720-multiagent-harness] trace_id={str(uuid.uuid4())[:8]} check={evaluate_command('git status', policy)}")
if __name__ == "__main__": main()
