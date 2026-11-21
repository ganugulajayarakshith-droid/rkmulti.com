"""Tests for M42 Agents — commission_rule."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m42_agents.commission_rule import CommissionRule


class CommissionRuleTests(unittest.TestCase):
    def test_percentage(self) -> None:
        rule = CommissionRule("mandi 5%", "percentage", "5", business_line="veg")
        self.assertTrue(rule.applies_to("veg", "1000"))
        self.assertEqual(rule.commission_for("1000"), Decimal("50.00"))

    def test_flat_capped(self) -> None:
        rule = CommissionRule("flat 20", "flat", "20")
        self.assertEqual(rule.commission_for("15"), Decimal("15.00"))

    def test_min_sales_gate(self) -> None:
        rule = CommissionRule("min", "percentage", "5", min_sales="1000")
        self.assertFalse(rule.applies_to("veg", "999"))
        self.assertTrue(rule.applies_to("veg", "1000"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CommissionRule("", "flat", "10")
        with self.assertRaises(ValueError):
            CommissionRule("x", "bogus", "10")


if __name__ == "__main__":
    unittest.main()
