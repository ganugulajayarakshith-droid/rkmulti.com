"""Tests for M60 Inter-Branch Inventory — stock_visibility."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.stock_tracker import StockTracker
from modules.m60_inter_branch.stock_visibility import StockVisibility


class StockVisibilityTests(unittest.TestCase):
    def setUp(self) -> None:
        self.visibility = StockVisibility()
        tracker_a = StockTracker()
        tracker_a.record("in", "p1", "100")
        tracker_b = StockTracker()
        tracker_b.record("in", "p1", "50")
        self.visibility.register("A", tracker_a)
        self.visibility.register("B", tracker_b)

    def test_branch_stock(self) -> None:
        self.assertEqual(self.visibility.branch_stock("A", "p1"), Decimal("100"))
        self.assertEqual(self.visibility.branch_stock("NOPE", "p1"), Decimal("0"))

    def test_total_stock(self) -> None:
        self.assertEqual(self.visibility.total_stock("p1"), Decimal("150"))

    def test_branches_with_stock(self) -> None:
        self.assertEqual(self.visibility.branches_with_stock("p1"), {"A": Decimal("100"), "B": Decimal("50")})

    def test_record_in_and_out(self) -> None:
        self.visibility.record_out("A", "p1", "30")
        self.visibility.record_in("B", "p1", "30")
        self.assertEqual(self.visibility.branch_stock("A", "p1"), Decimal("70"))
        self.assertEqual(self.visibility.branch_stock("B", "p1"), Decimal("80"))


if __name__ == "__main__":
    unittest.main()
