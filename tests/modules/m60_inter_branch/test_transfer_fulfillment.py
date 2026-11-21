"""Tests for M60 Inter-Branch Inventory — transfer_fulfillment."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.stock_tracker import StockTracker
from modules.m60_inter_branch.transfer_fulfillment import TransferFulfillment
from modules.m60_inter_branch.transfer_requisition import TransferRequisition


class TransferFulfillmentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.fulfillment = TransferFulfillment()
        tracker = StockTracker()
        tracker.record("in", "p1", "100")
        self.fulfillment.register_branch("A", tracker)

    def test_find_source(self) -> None:
        self.assertEqual(self.fulfillment.find_source("p1", "100"), "A")
        self.assertIsNone(self.fulfillment.find_source("p1", "101"))

    def test_plan_and_execute(self) -> None:
        requisition = TransferRequisition("REQ1", "A", "B")
        plan = self.fulfillment.plan(requisition, "p1", "30")
        self.assertEqual(plan.source_branch, "A")
        self.assertEqual(plan.available, Decimal("100"))
        self.fulfillment.execute(plan)
        self.assertEqual(self.fulfillment.available("A", "p1"), Decimal("70"))
        self.assertEqual(self.fulfillment.available("B", "p1"), Decimal("30"))

    def test_insufficient_stock_raises(self) -> None:
        requisition = TransferRequisition("REQ1", "A", "B")
        with self.assertRaises(ValueError):
            self.fulfillment.plan(requisition, "p1", "200")

    def test_total_available(self) -> None:
        self.assertEqual(self.fulfillment.total_available("p1"), Decimal("100"))


if __name__ == "__main__":
    unittest.main()
