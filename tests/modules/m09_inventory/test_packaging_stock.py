"""Tests for M09 Inventory — packaging_stock."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.packaging_stock import PackagingStock


class PackagingStockTests(unittest.TestCase):
    def test_add_use(self) -> None:
        stock = PackagingStock()
        stock.set_level("cans", "100")
        self.assertEqual(stock.add("cans", "50"), Decimal("150"))
        self.assertEqual(stock.use("cans", "30"), Decimal("120"))

    def test_use_insufficient_raises(self) -> None:
        stock = PackagingStock()
        stock.set_level("cans", "5")
        with self.assertRaises(ValueError):
            stock.use("cans", "6")


if __name__ == "__main__":
    unittest.main()
