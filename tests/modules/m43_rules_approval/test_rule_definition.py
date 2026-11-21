"""Tests for M43 Rules — rule_definition."""

from __future__ import annotations

import unittest

from modules.m43_rules_approval.rule_condition import RuleCondition
from modules.m43_rules_approval.rule_definition import RuleDefinition


class RuleDefinitionTests(unittest.TestCase):
    def test_all_conditions_must_pass(self) -> None:
        rule = RuleDefinition("big veg order", [
            RuleCondition("business_line", "eq", "veg"),
            RuleCondition("amount", "gte", "500"),
        ])
        self.assertTrue(rule.evaluate({"business_line": "veg", "amount": "600"}))
        self.assertFalse(rule.evaluate({"business_line": "veg", "amount": "400"}))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            RuleDefinition("", [RuleCondition("x", "eq", "y")])
        with self.assertRaises(ValueError):
            RuleDefinition("x", [])


if __name__ == "__main__":
    unittest.main()
