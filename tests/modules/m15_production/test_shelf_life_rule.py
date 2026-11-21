"""Tests for M15 Production — shelf_life_rule."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m15_production.shelf_life_rule import ShelfLifeRule


class ShelfLifeRuleTests(unittest.TestCase):
    def test_expiry_date(self) -> None:
        rule = ShelfLifeRule("p1", 90)
        self.assertEqual(rule.expiry_date("2026-01-01"), dt.date(2026, 4, 1))

    def test_days_remaining(self) -> None:
        rule = ShelfLifeRule("p1", 90)
        self.assertEqual(rule.days_remaining("2026-01-01", "2026-03-01"), 31)

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            ShelfLifeRule("p1", -1)


if __name__ == "__main__":
    unittest.main()
