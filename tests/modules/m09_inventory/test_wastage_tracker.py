"""Tests for M09 Inventory — wastage_tracker."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.wastage_tracker import WastageTracker


class WastageTrackerTests(unittest.TestCase):
    def test_total_wastage(self) -> None:
        tracker = WastageTracker()
        tracker.record_wastage("p1", "2", "spoiled")
        tracker.record_wastage("p2", "3")
        self.assertEqual(tracker.total_wastage(), Decimal("5"))
        self.assertEqual(tracker.total_wastage("p1"), Decimal("2"))

    def test_negative_raises(self) -> None:
        tracker = WastageTracker()
        with self.assertRaises(ValueError):
            tracker.record_wastage("p1", "-1")


if __name__ == "__main__":
    unittest.main()
