"""Tests for M43 Rules — rule_engine."""

from __future__ import annotations

import unittest

from modules.m43_rules_approval.rule_condition import RuleCondition
from modules.m43_rules_approval.rule_definition import RuleDefinition
from modules.m43_rules_approval.rule_engine import RuleEngine


class RuleEngineTests(unittest.TestCase):
    def _engine(self) -> RuleEngine:
        engine = RuleEngine()
        engine.add_rule(RuleDefinition("veg-order", [RuleCondition("business_line", "eq", "veg")], action="allow"))
        engine.add_rule(RuleDefinition("big-order", [RuleCondition("amount", "gte", "1000")], action="review"))
        return engine

    def test_evaluate(self) -> None:
        engine = self._engine()
        result = engine.evaluate({"business_line": "veg", "amount": "2000"})
        self.assertEqual(len(result), 2)

    def test_first_match(self) -> None:
        engine = self._engine()
        match = engine.first_match({"business_line": "fruits", "amount": "500"})
        self.assertIsNone(match)
        match = engine.first_match({"business_line": "veg", "amount": "500"})
        self.assertEqual(match.name, "veg-order")


if __name__ == "__main__":
    unittest.main()
