"""Tests for M09 Inventory — stock_clearance."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.stock_clearance import StockClearance


class StockClearanceTests(unittest.TestCase):
    def test_mark_and_get(self) -> None:
        clearance = StockClearance()
        clearance.mark_clearance("p1", "20", "near expiry")
        self.assertTrue(clearance.is_on_clearance("p1"))
        self.assertEqual(clearance.get_discount("p1"), Decimal("20"))

    def test_out_of_range_raises(self) -> None:
        clearance = StockClearance()
        with self.assertRaises(ValueError):
            clearance.mark_clearance("p1", "150")

    def test_remove(self) -> None:
        clearance = StockClearance()
        clearance.mark_clearance("p1", "10")
        self.assertTrue(clearance.remove("p1"))
        self.assertFalse(clearance.remove("p1"))


if __name__ == "__main__":
    unittest.main()
