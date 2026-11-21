"""Tests for M09 Inventory — consumable_stock."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.consumable_stock import ConsumableStock


class ConsumableStockTests(unittest.TestCase):
    def test_add_consume(self) -> None:
        stock = ConsumableStock()
        stock.set_level("detergent", "10")
        self.assertEqual(stock.add("detergent", "5"), Decimal("15"))
        self.assertEqual(stock.consume("detergent", "3"), Decimal("12"))

    def test_consume_insufficient_raises(self) -> None:
        stock = ConsumableStock()
        stock.set_level("detergent", "2")
        with self.assertRaises(ValueError):
            stock.consume("detergent", "3")


if __name__ == "__main__":
    unittest.main()
