"""Tests for M61 Franchise Finance — franchise_finance_report."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m61_franchise_finance.franchise_finance_report import FranchiseFinanceReport


class FranchiseFinanceReportTests(unittest.TestCase):
    def test_add_and_profit(self) -> None:
        report = FranchiseFinanceReport()
        report.add("F1", "veg", "1000", "600")
        report.add("F1", "kirana", "500", "200")
        report.add("F2", "veg", "2000", "1500")
        self.assertEqual(report.total_profit(), Decimal("1200"))
        self.assertEqual(report.franchise_profit("F1"), Decimal("700"))

    def test_summarize_and_narrate(self) -> None:
        report = FranchiseFinanceReport()
        report.add("F1", "veg", "1000", "500")
        report.add("F2", "veg", "2000", "1000")
        summary = report.summarize()
        self.assertEqual(summary["count"], 2)
        self.assertIn("total", summary)
        self.assertIn("Franchise profits", report.narrate())

    def test_empty_id_raises(self) -> None:
        report = FranchiseFinanceReport()
        with self.assertRaises(ValueError):
            report.add("  ", "veg", "100", "50")


if __name__ == "__main__":
    unittest.main()
