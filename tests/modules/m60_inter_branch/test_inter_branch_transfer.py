"""Tests for M60 Inter-Branch Inventory — inter_branch_transfer."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m60_inter_branch.inter_branch_transfer import InterBranchTransfer, TransferLine


class InterBranchTransferTests(unittest.TestCase):
    def test_create_and_total(self) -> None:
        transfer = InterBranchTransfer(
            "TR1", "A", "B",
            lines=[TransferLine("p1", Decimal("10")), TransferLine("p2", Decimal("5"))],
        )
        self.assertEqual(transfer.total_quantity(), Decimal("15"))
        self.assertEqual(transfer.status, "dispatched")

    def test_receive_flow(self) -> None:
        transfer = InterBranchTransfer("TR1", "A", "B")
        transfer.mark_in_transit()
        transfer.receive()
        self.assertEqual(transfer.status, "received")

    def test_cancel_received_raises(self) -> None:
        transfer = InterBranchTransfer("TR1", "A", "B")
        transfer.receive()
        with self.assertRaises(ValueError):
            transfer.cancel()

    def test_same_branch_raises(self) -> None:
        with self.assertRaises(ValueError):
            InterBranchTransfer("TR1", "A", "A")

    def test_mark_in_transit_from_dispatched_only(self) -> None:
        transfer = InterBranchTransfer("TR1", "A", "B")
        transfer.receive()
        with self.assertRaises(ValueError):
            transfer.mark_in_transit()

    def test_non_positive_quantity_raises(self) -> None:
        transfer = InterBranchTransfer("TR1", "A", "B")
        with self.assertRaises(ValueError):
            transfer.add_line("p1", "0")


if __name__ == "__main__":
    unittest.main()
