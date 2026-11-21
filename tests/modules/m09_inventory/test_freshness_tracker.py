"""Tests for M09 Inventory — freshness_tracker."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m09_inventory.freshness_tracker import FreshnessTracker


class FreshnessTrackerTests(unittest.TestCase):
    def test_age_days(self) -> None:
        tracker = FreshnessTracker()
        tracker.record_received("p1", "2026-10-01")
        self.assertEqual(tracker.age_days("p1", dt.date(2026, 10, 4)), 3)

    def test_is_fresh(self) -> None:
        tracker = FreshnessTracker()
        tracker.record_received("p1", "2026-10-01")
        self.assertTrue(tracker.is_fresh("p1", 5, dt.date(2026, 10, 3)))
        self.assertFalse(tracker.is_fresh("p1", 1, dt.date(2026, 10, 3)))

    def test_unknown_returns_none(self) -> None:
        self.assertIsNone(FreshnessTracker().age_days("nope"))


if __name__ == "__main__":
    unittest.main()
