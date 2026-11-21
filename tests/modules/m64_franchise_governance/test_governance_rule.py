"""Tests for M64 Franchise Governance — governance_rule."""

from __future__ import annotations

import unittest

from modules.m64_franchise_governance.governance_rule import GovernanceRuleEngine, condition


class GovernanceRuleEngineTests(unittest.TestCase):
    def test_evaluate(self) -> None:
        engine = GovernanceRuleEngine()
        engine.add_rule("high_fee", [condition("amount", "gte", "100000")], action="escalate")
        matches = engine.evaluate({"amount": "150000"})
        self.assertEqual(matches, [{"name": "high_fee", "action": "escalate"}])

    def test_no_match(self) -> None:
        engine = GovernanceRuleEngine()
        engine.add_rule("high_fee", [condition("amount", "gte", "100000")], action="escalate")
        self.assertEqual(engine.evaluate({"amount": "1000"}), [])

    def test_first_match(self) -> None:
        engine = GovernanceRuleEngine()
        engine.add_rule("high_fee", [condition("amount", "gte", "100000")], action="escalate")
        match = engine.first_match({"amount": "200000"})
        self.assertIsNotNone(match)
        self.assertEqual(match.name, "high_fee")

    def test_len(self) -> None:
        engine = GovernanceRuleEngine()
        engine.add_rule("r1", [condition("a", "eq", "1")])
        self.assertEqual(len(engine), 1)


if __name__ == "__main__":
    unittest.main()
