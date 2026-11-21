"""Tests for M44 Reconciliation — reconciliation_report."""

from __future__ import annotations

import unittest

from modules.m44_reconciliation.reconciliation_report import ReconciliationReport


class ReconciliationReportTests(unittest.TestCase):
    def test_aggregate(self) -> None:
        report = ReconciliationReport("daily")
        report.add({"mismatches": {"cash": {}}})
        report.add({"mismatches": {}})
        self.assertEqual(report.total_mismatches(), 1)
        self.assertFalse(report.is_clean())

    def test_clean_report(self) -> None:
        report = ReconciliationReport("daily")
        report.add({"mismatches": {}})
        self.assertTrue(report.is_clean())

    def test_invalid_add_raises(self) -> None:
        with self.assertRaises(ValueError):
            ReconciliationReport().add({"no_mismatches": {}})


if __name__ == "__main__":
    unittest.main()
