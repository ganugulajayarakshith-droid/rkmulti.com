"""Tests for M34 Loyalty — loyalty_calculator."""

from __future__ import annotations

import unittest

from modules.m34_loyalty.loyalty_calculator import LoyaltyCalculator


class LoyaltyCalculatorTests(unittest.TestCase):
    def test_earn_points_base(self) -> None:
        calculator = LoyaltyCalculator()
        self.assertEqual(calculator.earn_points("250"), 250)

    def test_tier_multiplier(self) -> None:
        calculator = LoyaltyCalculator()
        self.assertEqual(calculator.earn_points("250", points_balance=2000), 375)  # gold 1.5x

    def test_streak_bonus_capped_at_seven(self) -> None:
        calculator = LoyaltyCalculator()
        base = calculator.earn_points("100", streak_days=0)
        with_streak = calculator.earn_points("100", streak_days=7)
        self.assertEqual(with_streak, base + base * 7 // 100)

    def test_negative_spend_raises(self) -> None:
        with self.assertRaises(ValueError):
            LoyaltyCalculator().earn_points("-1")


if __name__ == "__main__":
    unittest.main()
