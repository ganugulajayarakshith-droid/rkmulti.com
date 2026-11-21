"""Tests for M07 Pricing Engine — margin_guard."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m07_pricing.margin_guard import MarginGuard


class MarginGuardTests(unittest.TestCase):
    def test_margin_percent(self) -> None:
        guard = MarginGuard()
        self.assertEqual(guard.margin_percent("100", "120"), Decimal("20"))

    def test_check_ok(self) -> None:
        guard = MarginGuard(min_margin_percent="10")
        check = guard.check("100", "120")
        self.assertTrue(check.ok)

    def test_check_below_min(self) -> None:
        guard = MarginGuard(min_margin_percent="10")
        self.assertFalse(guard.check("100", "105").ok)

    def test_enforce_raises_below_margin(self) -> None:
        guard = MarginGuard(min_margin_percent="10")
        with self.assertRaises(ValueError):
            guard.enforce("100", "105")
        self.assertEqual(guard.enforce("100", "120"), Decimal("120"))

    def test_zero_cost_raises(self) -> None:
        guard = MarginGuard()
        with self.assertRaises(ValueError):
            guard.margin_percent("0", "10")


if __name__ == "__main__":
    unittest.main()
