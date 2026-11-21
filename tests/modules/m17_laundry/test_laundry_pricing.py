"""Tests for M17 Laundry — laundry_pricing."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m17_laundry.laundry_pricing import LaundryPricing


class LaundryPricingTests(unittest.TestCase):
    def test_calculate(self) -> None:
        pricing = LaundryPricing()
        pricing.set_price("wash", "40", unit="kg")
        self.assertEqual(pricing.calculate("wash", "2.5"), Decimal("100.00"))

    def test_no_price_raises(self) -> None:
        with self.assertRaises(ValueError):
            LaundryPricing().calculate("wash", "1")


if __name__ == "__main__":
    unittest.main()
