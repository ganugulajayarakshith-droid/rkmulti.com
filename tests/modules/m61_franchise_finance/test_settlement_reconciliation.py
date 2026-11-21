"""Tests for M61 Franchise Finance — settlement_reconciliation."""

from __future__ import annotations

import unittest

from modules.m61_franchise_finance.settlement_reconciliation import SettlementReconciliation


class SettlementReconciliationTests(unittest.TestCase):
    def test_reconcile_match(self) -> None:
        reconciler = SettlementReconciliation()
        result = reconciler.reconcile({"S1": "2940.00"}, {"S1": "2940.00"})
        self.assertTrue(result["is_reconciled"])

    def test_reconcile_mismatch(self) -> None:
        reconciler = SettlementReconciliation()
        result = reconciler.reconcile({"S1": "2940.00"}, {"S1": "2900.00"})
        self.assertFalse(result["is_reconciled"])
        self.assertEqual(len(reconciler.alerts()), 1)

    def test_tolerance(self) -> None:
        reconciler = SettlementReconciliation(tolerance="1")
        result = reconciler.reconcile({"S1": "2940.00"}, {"S1": "2940.50"})
        self.assertTrue(result["is_reconciled"])


if __name__ == "__main__":
    unittest.main()
