"""Tests for M43 Rules — rule_condition."""

from __future__ import annotations

import unittest

from modules.m43_rules_approval.rule_condition import RuleCondition


class RuleConditionTests(unittest.TestCase):
    def test_equality_and_numeric(self) -> None:
        self.assertTrue(RuleCondition("business_line", "eq", "veg").evaluate({"business_line": "veg"}))
        self.assertTrue(RuleCondition("amount", "gte", "500").evaluate({"amount": "600"}))
        self.assertFalse(RuleCondition("amount", "lt", "500").evaluate({"amount": "600"}))

    def test_in_and_contains(self) -> None:
        self.assertTrue(RuleCondition("segment", "in", ["household", "hotel"]).evaluate({"segment": "hotel"}))
        self.assertTrue(RuleCondition("tags", "contains", "fresh").evaluate({"tags": ["fresh", "veg"]}))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            RuleCondition("", "eq", "x")
        with self.assertRaises(ValueError):
            RuleCondition("x", "bogus", "x")


if __name__ == "__main__":
    unittest.main()
