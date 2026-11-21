"""Tests for M38 Accounting — financial_report."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.expense import Expense
from modules.m38_accounting.financial_report import FinancialReport
from modules.m38_accounting.income import Income


class FinancialReportTests(unittest.TestCase):
    def test_totals(self) -> None:
        report = FinancialReport(
            incomes=[Income("1000", business_line="veg"), Income("500", business_line="kirana")],
            expenses=[Expense("300", category="rent", business_line="veg")],
        )
        self.assertEqual(report.total_income, Decimal("1500"))
        self.assertEqual(report.total_expense, Decimal("300"))
        self.assertEqual(report.net_profit, Decimal("1200"))

    def test_by_business_line(self) -> None:
        report = FinancialReport(
            incomes=[Income("1000", business_line="veg")],
            expenses=[Expense("200", category="rent", business_line="veg")],
        )
        self.assertEqual(report.by_business_line()["veg"]["profit"], "800")


if __name__ == "__main__":
    unittest.main()
