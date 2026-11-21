"""Tests for M60 Inter-Branch Inventory — stock_requisition_service."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m09_inventory.stock_tracker import StockTracker
from modules.m43_rules_approval.approval_workflow import ApprovalWorkflow
from modules.m60_inter_branch.stock_requisition_service import StockRequisitionService
from modules.m60_inter_branch.transfer_requisition import RequisitionLine


class StockRequisitionServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.workflow = ApprovalWorkflow([("10", "regional_manager")])
        self.service = StockRequisitionService(approval_workflow=self.workflow)

    def _seed_stock(self) -> None:
        tracker = StockTracker()
        tracker.record("in", "p1", "100")
        self.service.register_stock("A", tracker)

    def test_auto_approve_below_threshold(self) -> None:
        self._seed_stock()
        self.service.create_requisition("REQ1", "A", "B", lines=[RequisitionLine("p1", Decimal("5"))])
        self.service.submit("REQ1", "branch_manager")
        self.assertEqual(self.service.get("REQ1").status, "approved")
        self.assertFalse(self.service.needs_approval("REQ1"))

    def test_requires_approval_above_threshold(self) -> None:
        self._seed_stock()
        self.service.create_requisition("REQ1", "A", "B", lines=[RequisitionLine("p1", Decimal("20"))])
        self.service.submit("REQ1", "branch_manager")
        self.assertTrue(self.service.needs_approval("REQ1"))
        self.assertEqual(self.service.approvers_for("REQ1"), ["regional_manager"])
        self.assertEqual(self.service.get("REQ1").status, "submitted")

    def test_approve_and_execute(self) -> None:
        self._seed_stock()
        self.service.create_requisition("REQ1", "A", "B", lines=[RequisitionLine("p1", Decimal("20"))])
        self.service.submit("REQ1", "branch_manager")
        self.service.approve("REQ1", "regional_manager", "ok")
        transfer = self.service.execute("REQ1")
        self.assertEqual(transfer.status, "dispatched")
        self.assertEqual(self.service.get("REQ1").status, "fulfilled")
        self.assertEqual(self.service.stock("A", "p1"), Decimal("80"))
        self.assertEqual(self.service.stock("B", "p1"), Decimal("20"))

    def test_execute_without_approval_raises(self) -> None:
        self._seed_stock()
        self.service.create_requisition("REQ1", "A", "B", lines=[RequisitionLine("p1", Decimal("5"))])
        with self.assertRaises(ValueError):
            self.service.execute("REQ1")

    def test_reject(self) -> None:
        self._seed_stock()
        self.service.create_requisition("REQ1", "A", "B", lines=[RequisitionLine("p1", Decimal("20"))])
        self.service.submit("REQ1", "branch_manager")
        self.service.reject("REQ1", "regional_manager", "no")
        self.assertEqual(self.service.get("REQ1").status, "rejected")

    def test_unknown_requisition_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.service.submit("NOPE", "branch_manager")


if __name__ == "__main__":
    unittest.main()
