import unittest

from src.guardrails import evaluate_command, evaluate_tool_call


class ArgumentAwareGuardrailsTests(unittest.TestCase):
    def setUp(self):
        self.policy = {
            "blocked_patterns": ["mkfs", "dd if="],
            "require_approval_for": ["git push", "rm -rf"],
        }

    def test_safe_tool_call_is_allowed(self):
        result = evaluate_tool_call(
            "inspect_task",
            {"objective": "Review project architecture"},
            self.policy,
        )
        self.assertTrue(result["allowed"])
        self.assertEqual(result["reason"], "ok")

    def test_blocked_pattern_inside_arguments_is_rejected(self):
        result = evaluate_tool_call(
            "run_command",
            {"command": "mkfs /dev/sda"},
            self.policy,
        )
        self.assertFalse(result["allowed"])
        self.assertFalse(result["needs_approval"])
        self.assertIn("blocked:", result["reason"])

    def test_approval_pattern_inside_arguments_requires_approval(self):
        result = evaluate_tool_call(
            "run_command",
            {"command": "rm -rf /tmp/example"},
            self.policy,
        )
        self.assertFalse(result["allowed"])
        self.assertTrue(result["needs_approval"])
        self.assertIn("approval_required:", result["reason"])

    def test_policy_checks_tool_name_too(self):
        result = evaluate_tool_call(
            "git push",
            {},
            self.policy,
        )
        self.assertTrue(result["needs_approval"])

    def test_invalid_arguments_are_rejected(self):
        result = evaluate_tool_call(
            "run_command",
            ["not", "a", "dictionary"],
            self.policy,
        )
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "invalid_tool_arguments")

    def test_legacy_command_api_remains_compatible(self):
        result = evaluate_command("mkfs /dev/sda", self.policy)
        self.assertFalse(result["allowed"])


if __name__ == "__main__":
    unittest.main()
