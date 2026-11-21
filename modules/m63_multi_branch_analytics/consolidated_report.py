"""M63 Multi-Branch Analytics — consolidated_report.

Purpose
-------
Head Office consolidated report: aggregates income/expense via M38
FinancialReport and produces a narrative via M54 InsightGenerator and
ReportNarrator.

Boundary
--------
* Aggregation + narration. Money uses Decimal.

Code → tests/modules/m63_multi_branch_analytics/test_consolidated_report.py · 🔒 locked (M63).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict

from modules.m38_accounting.expense import Expense
from modules.m38_accounting.financial_report import FinancialReport
from modules.m38_accounting.income import Income
from modules.m54_copilot.insight_generator import InsightGenerator
from modules.m54_copilot.report_narrator import ReportNarrator


class ConsolidatedReport:
    def __init__(self) -> None:
        self._report = FinancialReport()
        self._insights = InsightGenerator()
        self._narrator = ReportNarrator()

    def add_income(self, income: Income) -> None:
        self._report.add_income(income)

    def add_expense(self, expense: Expense) -> None:
        self._report.add_expense(expense)

    @property
    def total_income(self) -> Decimal:
        return self._report.total_income

    @property
    def total_expense(self) -> Decimal:
        return self._report.total_expense

    @property
    def net_profit(self) -> Decimal:
        return self._report.net_profit

    def business_line_profits(self) -> Dict[str, Decimal]:
        by_line = self._report.by_business_line()
        return {line: Decimal(data["profit"]) for line, data in by_line.items()}

    def summary(self) -> Dict[str, Any]:
        return self._insights.generate(self.business_line_profits())

    def narrate(self) -> str:
        return self._narrator.narrate("Consolidated report", self.summary())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_income": str(self.total_income),
            "total_expense": str(self.total_expense),
            "net_profit": str(self.net_profit),
            "by_business_line": self._report.by_business_line(),
            "narrative": self.narrate(),
        }
