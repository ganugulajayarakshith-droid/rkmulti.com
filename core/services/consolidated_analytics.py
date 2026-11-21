"""M63 Consolidated Analytics & Reporting — persistence-aware service.

Persists branch metrics and consolidated income/expense entries, then computes
multi-branch totals, comparisons, scorecards, and the Head Office report by
reusing ``modules.m63_multi_branch_analytics``.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from core.repositories import AnalyticsRepository
from modules.m38_accounting.expense import Expense
from modules.m38_accounting.income import Income
from modules.m63_multi_branch_analytics.branch_comparison import BranchComparison
from modules.m63_multi_branch_analytics.branch_metric import BranchMetricSet
from modules.m63_multi_branch_analytics.branch_scorecard import BranchScorecard
from modules.m63_multi_branch_analytics.consolidated_report import ConsolidatedReport
from modules.m63_multi_branch_analytics.consolidation import Consolidation


def _clean(value: object) -> str:
    """Render a Decimal without trailing zeros (whole numbers become ints)."""
    number = Decimal(str(value))
    if number == number.to_integral_value():
        return str(int(number))
    return format(number, "f")


class ConsolidatedAnalyticsService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.repo = AnalyticsRepository(session)

    # -- branch metrics -----------------------------------------------------
    def set_metric(self, branch_code: str, name: str, value: object) -> Dict[str, Any]:
        BranchMetricSet(branch_code).set(name, value)  # validates
        return self.repo.set_metric(branch_code, name, value).to_dict()

    def set_metrics(self, branch_code: str, metrics: Dict[str, object]) -> Dict[str, Any]:
        metric_set = BranchMetricSet(branch_code)
        for name, value in metrics.items():
            metric_set.set(name, value)  # validates all before persisting
        for name, value in metrics.items():
            self.repo.set_metric(branch_code, name, value)
        return self.branch_metrics(branch_code)

    def branch_metrics(self, branch_code: str) -> Dict[str, Any]:
        rows = self.repo.metrics_for(branch_code)
        return {"branch_code": branch_code, "metrics": {row.name: _clean(row.value) for row in rows}}

    def branches(self) -> List[str]:
        return self.repo.branch_codes()

    def totals(self) -> Dict[str, str]:
        return {name: str(value) for name, value in self._consolidation().totals().items()}

    def metric_total(self, name: str) -> str:
        return str(self._consolidation().total_for(name))

    def branch_values(self, name: str) -> Dict[str, str]:
        return {branch: str(value) for branch, value in self._consolidation().branch_values(name).items()}

    def compare(self, name: str) -> Dict[str, Any]:
        return BranchComparison().compare(name, self.branch_values(name))

    def score(self, branch_code: str, weights: Dict[str, object]) -> Dict[str, Any]:
        scorecard = BranchScorecard(weights=weights)  # validates weights
        metrics = {row.name: str(row.value) for row in self.repo.metrics_for(branch_code)}
        return {
            "branch_code": branch_code,
            "score": str(scorecard.score(metrics)),
            "weights": {key: str(value) for key, value in scorecard.weights().items()},
        }

    # -- consolidated report -------------------------------------------------
    def record_income(self, amount: object, *, business_line: str = "veg") -> Dict[str, Any]:
        Income(amount, business_line=business_line)  # validates positivity
        return self.repo.add_entry("income", amount, business_line=business_line).to_dict()

    def record_expense(
        self,
        amount: object,
        *,
        category: str = "other",
        business_line: str = "veg",
    ) -> Dict[str, Any]:
        Expense(amount, category=category, business_line=business_line)  # validates
        return self.repo.add_entry("expense", amount, business_line=business_line, category=category).to_dict()

    def report(self) -> Dict[str, Any]:
        report = ConsolidatedReport()
        for entry in self.repo.entries():
            if entry.entry_type == "income":
                report.add_income(Income(_clean(entry.amount), business_line=entry.business_line, reference=entry.reference or ""))
            else:
                report.add_expense(
                    Expense(
                        _clean(entry.amount),
                        category=entry.category or "other",
                        business_line=entry.business_line,
                        reference=entry.reference or "",
                    )
                )
        return report.to_dict()

    # -- helpers ------------------------------------------------------------
    def _consolidation(self) -> Consolidation:
        consolidation = Consolidation()
        for branch_code in self.repo.branch_codes():
            metric_set = BranchMetricSet(branch_code)
            for row in self.repo.metrics_for(branch_code):
                metric_set.set(row.name, _clean(row.value))
            consolidation.add(metric_set)
        return consolidation
