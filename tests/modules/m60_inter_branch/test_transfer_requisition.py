"""Tests for M60 Inter-Branch Inventory — transfer_requisition."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m60_inter_branch.transfer_requisition import RequisitionLine, TransferRequisition


class TransferRequisitionTests(unittest.TestCase):
    def test_create_and_total(self) -> None:
        requisition = TransferRequisition(
            "REQ1", "A", "B",
            lines=[RequisitionLine("p1", Decimal("10")), RequisitionLine("p2", Decimal("5"))],
        )
        self.assertEqual(requisition.total_quantity(), Decimal("15"))

    def test_same_branch_raises(self) -> None:
        with self.assertRaises(ValueError):
            TransferRequisition("REQ1", "A", "A")

    def test_lifecycle(self) -> None:
        requisition = TransferRequisition("REQ1", "A", "B")
        requisition.submit()
        requisition.approve()
        requisition.fulfil()
        self.assertEqual(requisition.status, "fulfilled")

    def test_invalid_transition_raises(self) -> None:
        requisition = TransferRequisition("REQ1", "A", "B")
        with self.assertRaises(ValueError):
            requisition.approve()

    def test_cancel_from_draft(self) -> None:
        requisition = TransferRequisition("REQ1", "A", "B")
        requisition.cancel()
        self.assertEqual(requisition.status, "cancelled")

    def test_non_positive_quantity_raises(self) -> None:
        requisition = TransferRequisition("REQ1", "A", "B")
        with self.assertRaises(ValueError):
            requisition.add_line("p1", "0")


if __name__ == "__main__":
    unittest.main()
