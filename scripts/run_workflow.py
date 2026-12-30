"""Run the end-to-end calculator workflow and print a readable summary."""
import json
from pathlib import Path

from src.engine import run_task

if __name__ == "__main__":
    result = run_task(Path(__file__).resolve().parents[1])
    print("Trace ID:", result["trace_id"])
    print("Accepted:", result["accepted"])
    print("Files created:", result["files"])
    print("Review reason:", result["review_reason"])
    print("Audit events:", len(result["audit"]))
    print()
    print("Test output (tail):")
    print("\\n".join(result["test_output"].splitlines()[-10:]))
