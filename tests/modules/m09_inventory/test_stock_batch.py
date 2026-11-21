"""Tests for M09 Inventory — stock_batch."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m09_inventory.stock_batch import StockBatch


class StockBatchTests(unittest.TestCase):
    def test_deduct(self) -> None:
        batch = StockBatch("b1", "p1", "10")
        self.assertEqual(batch.deduct("4"), Decimal("6"))
        with self.assertRaises(ValueError):
            batch.deduct("100")

    def test_expiry(self) -> None:
        batch = StockBatch("b1", "p1", "10", expiry_date="2026-12-31")
        self.assertTrue(batch.is_expired(dt.date(2027, 1, 1)))
        self.assertFalse(batch.is_expired(dt.date(2026, 12, 1)))
        self.assertEqual(batch.days_to_expiry(dt.date(2026, 12, 1)), 30)

    def test_no_expiry(self) -> None:
        batch = StockBatch("b1", "p1", "10")
        self.assertFalse(batch.is_expired())

    def test_negative_quantity_raises(self) -> None:
        with self.assertRaises(ValueError):
            StockBatch("b1", "p1", "-1")


if __name__ == "__main__":
    unittest.main()
