"""Tests for M07 Pricing Engine — product_price_calc."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m07_pricing.product_price_calc import (
    apply_discount,
    calculate_amount,
    calculate_discount,
)


class ProductPriceCalcTests(unittest.TestCase):
    def test_calculate_amount(self) -> None:
        self.assertEqual(calculate_amount("2.2", "60"), Decimal("132.00"))

    def test_calculate_amount_rounds_half_up(self) -> None:
        self.assertEqual(calculate_amount("1.005", "10"), Decimal("10.05"))

    def test_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            calculate_amount("-1", "10")

    def test_discount(self) -> None:
        self.assertEqual(calculate_discount("100", "10"), Decimal("10.00"))
        self.assertEqual(apply_discount("100", "10"), Decimal("90.00"))


if __name__ == "__main__":
    unittest.main()
