"""Tests for M05 Product Catalog — product_price_list."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m05_catalog.product_price_list import ProductPriceList


class ProductPriceListTests(unittest.TestCase):
    def test_set_and_get_price(self) -> None:
        plist = ProductPriceList("pl1", "Retail")
        plist.set_price("p1", "40")
        self.assertEqual(plist.get_price("p1"), Decimal("40"))

    def test_set_many(self) -> None:
        plist = ProductPriceList("pl1", "Retail")
        plist.set_many([("p1", "10"), ("p2", "20")])
        self.assertEqual(len(plist), 2)

    def test_negative_price_raises(self) -> None:
        plist = ProductPriceList("pl1", "Retail")
        with self.assertRaises(ValueError):
            plist.set_price("p1", "-1")

    def test_remove(self) -> None:
        plist = ProductPriceList("pl1", "Retail")
        plist.set_price("p1", "10")
        self.assertTrue(plist.remove("p1"))
        self.assertFalse(plist.remove("p1"))


if __name__ == "__main__":
    unittest.main()
