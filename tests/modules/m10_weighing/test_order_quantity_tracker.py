"""Tests for M10 Weighing — order_quantity_tracker."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m10_weighing.order_quantity_tracker import OrderQuantityTracker


class OrderQuantityTrackerTests(unittest.TestCase):
    def test_billable_and_variance(self) -> None:
        tracker = OrderQuantityTracker()
        tracker.set_ordered("item1", "2.0")
        tracker.set_actual("item1", "2.2")
        self.assertEqual(tracker.billable("item1"), Decimal("2.2"))
        self.assertEqual(tracker.variance("item1"), Decimal("0.2"))

    def test_summary(self) -> None:
        tracker = OrderQuantityTracker()
        tracker.set_ordered("item1", "2.0")
        summary = tracker.summary("item1")
        self.assertEqual(summary["ordered"], "2.0")
        self.assertEqual(summary["billable"], "2.0")


if __name__ == "__main__":
    unittest.main()
