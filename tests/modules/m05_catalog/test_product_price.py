"""Tests for M05 Product Catalog — product_price."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m05_catalog.product_price import ProductPrice


class ProductPriceTests(unittest.TestCase):
    def test_create(self) -> None:
        price = ProductPrice("p1", "40.50")
        self.assertEqual(price.price, Decimal("40.50"))

    def test_negative_price_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductPrice("p1", "-1")

    def test_is_effective(self) -> None:
        price = ProductPrice("p1", "40", effective_from="2026-01-01", effective_to="2026-12-31")
        self.assertTrue(price.is_effective(dt.date(2026, 6, 1)))
        self.assertFalse(price.is_effective(dt.date(2027, 1, 1)))

    def test_to_dict(self) -> None:
        data = ProductPrice("p1", "40").to_dict()
        self.assertEqual(data["price"], "40")


if __name__ == "__main__":
    unittest.main()
