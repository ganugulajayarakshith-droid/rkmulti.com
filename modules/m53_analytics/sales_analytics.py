"""M53 Analytics — sales_analytics.

Purpose
-------
Sales metrics: total sales, order count, average order value, and sales by
business line.

Boundary
--------
* Aggregation only. Sales records originate in M12/M13.

Code → tests/modules/m53_analytics/test_sales_analytics.py · 🔒 locked (M53).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List


class SalesAnalytics:
    """Aggregates sales records."""

    def __init__(self) -> None:
        self._records: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"SAN-0001: invalid decimal {value!r}") from exc

    def add(self, amount: object, business_line: str) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("SAN-0002: amount must be positive")
        self._records.append({"amount": amount_dec, "business_line": business_line.strip() or "general"})

    def total_sales(self) -> Decimal:
        return sum((record["amount"] for record in self._records), Decimal("0"))

    def average_order_value(self) -> Decimal:
        if not self._records:
            return Decimal("0")
        return self.total_sales() / len(self._records)

    def by_business_line(self) -> Dict[str, Decimal]:
        result: Dict[str, Decimal] = {}
        for record in self._records:
            result[record["business_line"]] = result.get(record["business_line"], Decimal("0")) + record["amount"]
        return result

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_sales": str(self.total_sales()),
            "count": len(self._records),
            "average_order_value": str(self.average_order_value()),
            "by_business_line": {k: str(v) for k, v in self.by_business_line().items()},
        }

    def __len__(self) -> int:
        return len(self._records)
