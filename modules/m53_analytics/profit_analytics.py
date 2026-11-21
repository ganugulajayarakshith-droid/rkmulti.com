"""M53 Analytics — profit_analytics.

Purpose
-------
Profit and margin metrics per business line from revenue and cost figures.

Boundary
--------
* Aggregation only. Cost allocation lives in M38.

Code → tests/modules/m53_analytics/test_profit_analytics.py · 🔒 locked (M53).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List


class ProfitAnalytics:
    """Aggregates profit per business line."""

    def __init__(self) -> None:
        self._records: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PRF-0001: invalid decimal {value!r}") from exc

    def add(self, business_line: str, revenue: object, cost: object) -> None:
        if not business_line.strip():
            raise ValueError("PRF-0002: business_line cannot be empty")
        self._records.append(
            {"business_line": business_line.strip(), "revenue": self._dec(revenue), "cost": self._dec(cost)}
        )

    def profit(self, business_line: str) -> Decimal:
        return sum(
            (r["revenue"] - r["cost"] for r in self._records if r["business_line"] == business_line), Decimal("0")
        )

    def margin(self, business_line: str) -> Decimal:
        revenue = sum((r["revenue"] for r in self._records if r["business_line"] == business_line), Decimal("0"))
        if revenue == 0:
            return Decimal("0")
        return self.profit(business_line) / revenue

    def total_profit(self) -> Decimal:
        return sum((self.profit(line) for line in self.business_lines()), Decimal("0"))

    def business_lines(self) -> List[str]:
        return sorted({r["business_line"] for r in self._records})

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_profit": str(self.total_profit()),
            "by_business_line": {
                line: {"profit": str(self.profit(line)), "margin": str(self.margin(line))}
                for line in self.business_lines()
            },
        }

    def __len__(self) -> int:
        return len(self._records)
