import argparse
import json
from pathlib import Path

from src.engine import MultiAgentEngine

POLICY_PATH = Path("config/policy.json")

def load_policy(path: Path = POLICY_PATH) -> dict:
    """Load the execution policy from JSON."""
    return json.loads(path.read_text(encoding="utf-8"))

def main():
    parser = argparse.ArgumentParser(
        description="KONGALI1720 Multi-Agent Execution Engine"
    )
    parser.add_argument(
        "task",
        nargs="?",
        default="Validate multi-agent execution engine",
    )
    args = parser.parse_args()

    engine = MultiAgentEngine()
    result = engine.run(args.task)

    print(json.dumps({
        "task_id": result.task_id,
        "trace_id": result.trace_id,
        "status": result.status,
        "output": result.output,
        "review": result.review,
    }, indent=2))

    if result.status != "completed":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
