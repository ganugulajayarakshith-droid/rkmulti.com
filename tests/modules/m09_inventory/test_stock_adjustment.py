"""Tests for M09 Inventory — stock_adjustment."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.stock_adjustment import StockAdjustment


class StockAdjustmentTests(unittest.TestCase):
    def test_net_adjustment(self) -> None:
        adj = StockAdjustment()
        adj.record("p1", "-2", "shrinkage")
        adj.record("p1", "5", "recount")
        self.assertEqual(adj.net_adjustment("p1"), Decimal("3"))

    def test_adjustments_for(self) -> None:
        adj = StockAdjustment()
        adj.record("p1", "1")
        adj.record("p2", "2")
        self.assertEqual(len(adj.adjustments_for("p1")), 1)

    def test_empty_product_id_raises(self) -> None:
        adj = StockAdjustment()
        with self.assertRaises(ValueError):
            adj.record("  ", "1")


if __name__ == "__main__":
    unittest.main()
