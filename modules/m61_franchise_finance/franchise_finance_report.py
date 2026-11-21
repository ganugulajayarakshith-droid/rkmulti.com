"""M61 Franchise Finance — franchise_finance_report.

Purpose
-------
Franchise finance summary: per-business-line profit via M53 ProfitAnalytics and
a cross-franchisee narrative via M54 InsightGenerator/ReportNarrator.

Boundary
--------
* Aggregation + narration. Money uses Decimal.

Code → tests/modules/m61_franchise_finance/test_franchise_finance_report.py · 🔒 locked (M61).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict

from modules.m53_analytics.profit_analytics import ProfitAnalytics
from modules.m54_copilot.insight_generator import InsightGenerator
from modules.m54_copilot.report_narrator import ReportNarrator


class FranchiseFinanceReport:
    def __init__(self) -> None:
        self._analytics = ProfitAnalytics()
        self._franchise_profits: Dict[str, Decimal] = {}
        self._insights = InsightGenerator()
        self._narrator = ReportNarrator()

    def add(self, franchise_id: str, business_line: str, revenue: object, cost: object) -> None:
        if not franchise_id.strip():
            raise ValueError("FFR-0001: franchise_id cannot be empty")
        self._analytics.add(business_line, revenue, cost)
        profit = Decimal(str(revenue)) - Decimal(str(cost))
        self._franchise_profits[franchise_id.strip()] = self._franchise_profits.get(franchise_id.strip(), Decimal("0")) + profit

    def total_profit(self) -> Decimal:
        return self._analytics.total_profit()

    def franchise_profit(self, franchise_id: str) -> Decimal:
        return self._franchise_profits.get(franchise_id, Decimal("0"))

    def by_business_line(self) -> Dict[str, Any]:
        return self._analytics.to_dict()

    def summarize(self) -> Dict[str, Any]:
        return self._insights.generate(self._franchise_profits)

    def narrate(self) -> str:
        return self._narrator.narrate("Franchise profits", self.summarize())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_profit": str(self.total_profit()),
            "by_business_line": self.by_business_line(),
            "franchise_profits": {fid: str(profit) for fid, profit in self._franchise_profits.items()},
            "narrative": self.narrate(),
        }
