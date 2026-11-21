"""Tests for M44 Reconciliation — reconciliation_engine."""

from __future__ import annotations

import unittest

from modules.m44_reconciliation.reconciliation_engine import ReconciliationEngine


class ReconciliationEngineTests(unittest.TestCase):
    def test_reconcile_with_mismatch(self) -> None:
        engine = ReconciliationEngine()
        result = engine.reconcile({"cash": "1000", "bank": "500"}, {"cash": "1000", "bank": "480"})
        self.assertFalse(result["is_reconciled"])
        self.assertEqual(result["mismatches"]["bank"]["variance"], "-20")
        self.assertEqual(len(engine.alerts()), 1)

    def test_reconcile_within_tolerance(self) -> None:
        engine = ReconciliationEngine(tolerance="5")
        result = engine.reconcile({"cash": "1000"}, {"cash": "1003"})
        self.assertTrue(result["is_reconciled"])

    def test_invalid_tolerance_raises(self) -> None:
        with self.assertRaises(ValueError):
            ReconciliationEngine("-1")


if __name__ == "__main__":
    unittest.main()
