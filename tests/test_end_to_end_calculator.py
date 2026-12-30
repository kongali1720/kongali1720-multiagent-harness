import unittest
from pathlib import Path

from src.engine import run_task


class TestEndToEndCalculator(unittest.TestCase):
    def test_calculator_closed_loop(self):
        result = run_task(Path(__file__).resolve().parents[1])
        self.assertTrue(result["accepted"], msg=result["test_output"])
        self.assertIn("calculator.py", result["files"])
        self.assertIn("test_calculator.py", result["files"])
        self.assertIn("OK", result["test_output"])
        self.assertNotIn("FAILED", result["test_output"])
        self.assertGreaterEqual(len(result["audit"]), 5)
        trace_ids = {e["trace_id"] for e in result["audit"]}
        self.assertEqual(len(trace_ids), 1)
        self.assertTrue(result["review_reason"])


if __name__ == "__main__":
    unittest.main()
