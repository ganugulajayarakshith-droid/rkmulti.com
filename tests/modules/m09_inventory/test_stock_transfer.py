"""Tests for M09 Inventory — stock_transfer."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.stock_transfer import StockTransfer


class StockTransferTests(unittest.TestCase):
    def test_transfer(self) -> None:
        transfer = StockTransfer()
        transfer.transfer("p1", "5", "shop", "godown")
        self.assertEqual(transfer.total_transferred("p1"), Decimal("5"))

    def test_same_location_raises(self) -> None:
        transfer = StockTransfer()
        with self.assertRaises(ValueError):
            transfer.transfer("p1", "5", "shop", "shop")

    def test_non_positive_raises(self) -> None:
        transfer = StockTransfer()
        with self.assertRaises(ValueError):
            transfer.transfer("p1", "0", "a", "b")


if __name__ == "__main__":
    unittest.main()
