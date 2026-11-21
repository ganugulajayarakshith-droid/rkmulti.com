"""Tests for M63 Multi-Branch Analytics — consolidated_report."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.expense import Expense
from modules.m38_accounting.income import Income
from modules.m63_multi_branch_analytics.consolidated_report import ConsolidatedReport


class ConsolidatedReportTests(unittest.TestCase):
    def test_profit_and_narrative(self) -> None:
        report = ConsolidatedReport()
        report.add_income(Income("10000", business_line="veg"))
        report.add_expense(Expense("4000", category="cogs", business_line="veg"))
        self.assertEqual(report.total_income, Decimal("10000"))
        self.assertEqual(report.net_profit, Decimal("6000"))
        self.assertEqual(report.business_line_profits()["veg"], Decimal("6000"))
        self.assertIn("Consolidated report", report.narrate())

    def test_to_dict(self) -> None:
        report = ConsolidatedReport()
        report.add_income(Income("100", business_line="kirana"))
        data = report.to_dict()
        self.assertEqual(data["total_income"], "100")


if __name__ == "__main__":
    unittest.main()
