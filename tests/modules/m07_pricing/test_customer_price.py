"""Tests for M07 Pricing Engine — customer_price."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m07_pricing.customer_price import CustomerPrice


class CustomerPriceTests(unittest.TestCase):
    def test_create(self) -> None:
        price = CustomerPrice("c1", "p1", "38")
        self.assertEqual(price.price, Decimal("38"))

    def test_applies_on(self) -> None:
        price = CustomerPrice("c1", "p1", "38", effective_to="2026-12-31")
        self.assertTrue(price.applies_on(dt.date(2026, 6, 1)))
        self.assertFalse(price.applies_on(dt.date(2027, 1, 1)))

    def test_negative_price_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerPrice("c1", "p1", "-1")


if __name__ == "__main__":
    unittest.main()
