class Reviewer:
    """Independent deterministic validation of execution evidence."""

    def review(self, results: list[dict]) -> dict:
        failed = [
            item for item in results
            if item["status"] != "passed"
        ]

        passed = len(results) > 0 and not failed

        return {
            "approved": passed,
            "total_steps": len(results),
            "failed_steps": len(failed),
            "findings": failed,
            "verdict": "APPROVED" if passed else "REJECTED",
        }
