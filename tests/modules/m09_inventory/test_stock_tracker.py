"""Tests for M09 Inventory — stock_tracker."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.stock_tracker import StockTracker


class StockTrackerTests(unittest.TestCase):
    def test_net_quantity(self) -> None:
        tracker = StockTracker()
        tracker.record("in", "p1", "10")
        tracker.record("out", "p1", "4")
        tracker.record("in", "p1", "2")
        self.assertEqual(tracker.net_quantity("p1"), Decimal("8"))

    def test_invalid_type_raises(self) -> None:
        tracker = StockTracker()
        with self.assertRaises(ValueError):
            tracker.record("sideways", "p1", "1")

    def test_movements_for(self) -> None:
        tracker = StockTracker()
        tracker.record("in", "p1", "1")
        tracker.record("in", "p2", "2")
        self.assertEqual(len(tracker.movements_for("p1")), 1)


if __name__ == "__main__":
    unittest.main()
