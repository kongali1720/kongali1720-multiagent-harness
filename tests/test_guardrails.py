import unittest

from src.guardrails import evaluate_command, evaluate_tool_call


class ArgumentAwareGuardrailTests(unittest.TestCase):
    def test_safe_tool_call_allowed(self):
        result = evaluate_tool_call(
            "inspect",
            {"objective": "review architecture"},
            {"blocked_patterns": [], "require_approval_for": []},
        )
        self.assertTrue(result["allowed"])

    def test_blocked_pattern_in_arguments(self):
        result = evaluate_tool_call(
            "run_command",
            {"command": "rm -rf /tmp/data"},
            {"blocked_patterns": ["rm -rf"]},
        )
        self.assertFalse(result["allowed"])
        self.assertFalse(result["needs_approval"])

    def test_approval_pattern_in_arguments(self):
        result = evaluate_tool_call(
            "git_operation",
            {"command": "git push origin main"},
            {"require_approval_for": ["git push"]},
        )
        self.assertTrue(result["needs_approval"])

    def test_tool_name_is_checked(self):
        result = evaluate_tool_call(
            "dangerous_tool",
            {},
            {"blocked_patterns": ["dangerous_tool"]},
        )
        self.assertFalse(result["allowed"])

    def test_invalid_arguments_rejected(self):
        result = evaluate_tool_call(
            "inspect",
            ["not", "a", "dict"],
            {},
        )
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "invalid_tool_arguments")

    def test_legacy_api_remains_compatible(self):
        result = evaluate_command(
            "rm -rf /tmp/data",
            {"blocked_patterns": ["rm -rf"]},
        )
        self.assertFalse(result["allowed"])


if __name__ == "__main__":
    unittest.main()
