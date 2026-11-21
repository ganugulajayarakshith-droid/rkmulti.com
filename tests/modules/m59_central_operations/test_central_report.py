"""Tests for M59 Central Operations — central_report."""

from __future__ import annotations

import unittest

from modules.m59_central_operations.central_report import CentralReport


class CentralReportTests(unittest.TestCase):
    def test_build(self) -> None:
        report = CentralReport()
        result = report.build("Sales", ["branch", "revenue"], [["B001", "100"], ["B002", "200"]])
        self.assertEqual(result["row_count"], 2)
        self.assertEqual(result["totals"][1], "300")

    def test_reconcile_match(self) -> None:
        report = CentralReport()
        result = report.reconcile({"B001": "100", "B002": "200"}, {"B001": "100", "B002": "200"})
        self.assertTrue(result["is_reconciled"])

    def test_reconcile_mismatch(self) -> None:
        report = CentralReport()
        result = report.reconcile({"B001": "100"}, {"B001": "90"})
        self.assertFalse(result["is_reconciled"])
        self.assertIn("B001", result["mismatches"])
        self.assertEqual(len(report.alerts()), 1)


if __name__ == "__main__":
    unittest.main()
