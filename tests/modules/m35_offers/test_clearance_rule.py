"""Tests for M35 Offers — clearance_rule."""

from __future__ import annotations

import unittest

from modules.m35_offers.clearance_rule import ClearanceRule


class ClearanceRuleTests(unittest.TestCase):
    def test_evaluate(self) -> None:
        rule = ClearanceRule("aged stock", min_stock_age_days=180, min_quantity="10")
        self.assertTrue(rule.evaluate(stock_age_days=200, quantity="15"))
        self.assertFalse(rule.evaluate(stock_age_days=100, quantity="15"))
        self.assertFalse(rule.evaluate(stock_age_days=200, quantity="5"))

    def test_expiry_rule(self) -> None:
        rule = ClearanceRule("near expiry", max_expiry_days=3)
        self.assertTrue(rule.evaluate(expiry_days=2))
        self.assertFalse(rule.evaluate(expiry_days=5))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            ClearanceRule("")
        with self.assertRaises(ValueError):
            ClearanceRule("x", min_quantity="abc")


if __name__ == "__main__":
    unittest.main()
