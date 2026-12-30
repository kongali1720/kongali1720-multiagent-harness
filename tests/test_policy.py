import unittest
from src.agent import load_policy
from src.guardrails import evaluate_command
class PolicyGuardrailTests(unittest.TestCase):
    def test_safe(self): self.assertTrue(evaluate_command("git status", load_policy())["allowed"])
    def test_gate(self): self.assertTrue(evaluate_command("git push origin main", load_policy())["needs_approval"])
    def test_block(self): self.assertFalse(evaluate_command("dd if=/dev/zero of=/dev/sda", load_policy())["allowed"])
if __name__ == "__main__": unittest.main()
