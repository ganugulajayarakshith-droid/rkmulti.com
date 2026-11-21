"""Tests for M09 Inventory — expiry_tracker."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m09_inventory.expiry_tracker import ExpiryTracker
from modules.m09_inventory.stock_batch import StockBatch


class ExpiryTrackerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tracker = ExpiryTracker()
        self.tracker.add_batch(StockBatch("b1", "p1", "5", expiry_date="2026-12-31"))
        self.tracker.add_batch(StockBatch("b2", "p1", "3", expiry_date="2020-01-01"))
        self.tracker.add_batch(StockBatch("b3", "p2", "8"))

    def test_expired(self) -> None:
        expired = self.tracker.expired(dt.date(2026, 1, 1))
        self.assertEqual([b.batch_id for b in expired], ["b2"])

    def test_expiring_soon(self) -> None:
        soon = self.tracker.expiring_soon(30, dt.date(2026, 12, 15))
        self.assertEqual([b.batch_id for b in soon], ["b1"])

    def test_batches_for(self) -> None:
        self.assertEqual(len(self.tracker.batches_for("p1")), 2)


if __name__ == "__main__":
    unittest.main()
