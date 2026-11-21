"""M63 Multi-Branch Analytics — branch_analytics_service.

Purpose
-------
Orchestrates multi-branch analytics: registers branch metric sets, consolidates
totals, compares branches, and maintains the HO consolidated report.

Boundary
--------
* Orchestration only. Data/calculation lives in sibling files.

Code → tests/modules/m63_multi_branch_analytics/test_branch_analytics_service.py · 🔒 locked (M63).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict

from modules.m38_accounting.expense import Expense
from modules.m38_accounting.income import Income
from modules.m63_multi_branch_analytics.branch_comparison import BranchComparison
from modules.m63_multi_branch_analytics.branch_metric import BranchMetricSet
from modules.m63_multi_branch_analytics.consolidated_report import ConsolidatedReport
from modules.m63_multi_branch_analytics.consolidation import Consolidation


class BranchAnalyticsService:
    def __init__(self) -> None:
        self._consolidation = Consolidation()
        self._comparison = BranchComparison()
        self._report = ConsolidatedReport()

    def add_branch(self, metric_set: BranchMetricSet) -> None:
        self._consolidation.add(metric_set)

    def total(self, metric_name: str) -> Decimal:
        return self._consolidation.total_for(metric_name)

    def totals(self) -> Dict[str, Decimal]:
        return self._consolidation.totals()

    def branch_values(self, metric_name: str) -> Dict[str, Decimal]:
        return self._consolidation.branch_values(metric_name)

    def compare(self, metric_name: str) -> Dict[str, Any]:
        return self._comparison.compare(metric_name, self.branch_values(metric_name))

    def add_income(self, income: Income) -> None:
        self._report.add_income(income)

    def add_expense(self, expense: Expense) -> None:
        self._report.add_expense(expense)

    def report(self) -> ConsolidatedReport:
        return self._report

    def branch_count(self) -> int:
        return len(self._consolidation)
