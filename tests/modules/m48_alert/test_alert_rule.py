"""Tests for M48 Alert — alert_rule."""

from __future__ import annotations

import unittest

from modules.m48_alert.alert_rule import AlertRule


class AlertRuleTests(unittest.TestCase):
    def test_numeric_match(self) -> None:
        rule = AlertRule("low-stock", "stock", "lt", "10")
        self.assertTrue(rule.matches({"stock": "5"}))
        self.assertFalse(rule.matches({"stock": "15"}))

    def test_contains_match(self) -> None:
        rule = AlertRule("veg", "business_line", "contains", "veg")
        self.assertTrue(rule.matches({"business_line": "veg"}))

    def test_missing_field_does_not_match(self) -> None:
        rule = AlertRule("low-stock", "stock", "lt", "10")
        self.assertFalse(rule.matches({}))

    def test_invalid_operator_raises(self) -> None:
        with self.assertRaises(ValueError):
            AlertRule("x", "stock", "approx", "10")


if __name__ == "__main__":
    unittest.main()
