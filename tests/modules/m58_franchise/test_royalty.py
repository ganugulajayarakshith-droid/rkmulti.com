"""Tests for M58 Franchise Management — royalty."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m58_franchise.royalty import RoyaltyCalculator, RoyaltyTier


class RoyaltyTests(unittest.TestCase):
    def test_flat_royalty(self) -> None:
        calculator = RoyaltyCalculator("5")
        self.assertEqual(calculator.royalty_for("10000"), Decimal("500.00"))

    def test_minimum_guarantee(self) -> None:
        calculator = RoyaltyCalculator("5", minimum_guarantee="1000")
        self.assertEqual(calculator.royalty_for("100"), Decimal("1000.00"))

    def test_progressive_tiers(self) -> None:
        calculator = RoyaltyCalculator(
            "5",
            tiers=[RoyaltyTier(Decimal("1000"), Decimal("10"))],
        )
        # 0–1000 at 5% = 50; above 1000 at 10%.
        self.assertEqual(calculator.royalty_for("2000"), Decimal("150.00"))

    def test_zero_revenue(self) -> None:
        calculator = RoyaltyCalculator("5")
        self.assertEqual(calculator.royalty_for("0"), Decimal("0"))

    def test_negative_revenue_raises(self) -> None:
        calculator = RoyaltyCalculator("5")
        with self.assertRaises(ValueError):
            calculator.royalty_for("-1")

    def test_invalid_base_rate_raises(self) -> None:
        with self.assertRaises(ValueError):
            RoyaltyCalculator("101")


if __name__ == "__main__":
    unittest.main()
