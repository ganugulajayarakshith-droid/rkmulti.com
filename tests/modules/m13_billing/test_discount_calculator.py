"""Tests for M13 Billing — discount_calculator."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m13_billing.discount_calculator import DiscountCalculator


class DiscountCalculatorTests(unittest.TestCase):
    def test_percent(self) -> None:
        self.assertEqual(DiscountCalculator.percent("100", "10"), Decimal("10.00"))

    def test_flat(self) -> None:
        self.assertEqual(DiscountCalculator.flat("100", "25"), Decimal("25.00"))
        with self.assertRaises(ValueError):
            DiscountCalculator.flat("100", "150")

    def test_apply(self) -> None:
        calc = DiscountCalculator()
        self.assertEqual(calc.apply("100", flat="10"), Decimal("90.00"))


if __name__ == "__main__":
    unittest.main()
