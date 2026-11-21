"""Tests for M60 Inter-Branch Inventory — transfer_reconciliation."""

from __future__ import annotations

import unittest

from modules.m60_inter_branch.transfer_reconciliation import TransferReconciliation


class TransferReconciliationTests(unittest.TestCase):
    def test_reconcile_match(self) -> None:
        reconciler = TransferReconciliation()
        result = reconciler.reconcile({"TR1": "10"}, {"TR1": "10"})
        self.assertTrue(result["is_reconciled"])

    def test_reconcile_mismatch(self) -> None:
        reconciler = TransferReconciliation()
        result = reconciler.reconcile({"TR1": "10"}, {"TR1": "8"})
        self.assertFalse(result["is_reconciled"])
        self.assertEqual(result["mismatches"]["TR1"]["variance"], "-2")
        self.assertEqual(len(reconciler.alerts()), 1)

    def test_tolerance(self) -> None:
        reconciler = TransferReconciliation(tolerance="1")
        result = reconciler.reconcile({"TR1": "10"}, {"TR1": "10.5"})
        self.assertTrue(result["is_reconciled"])


if __name__ == "__main__":
    unittest.main()
