"""M53 Analytics — customer_analytics.

Purpose
-------
Customer metrics: total customers, average spend, and top customers by spend.

Boundary
--------
* Aggregation only. Customer data lives in M04.

Code → tests/modules/m53_analytics/test_customer_analytics.py · 🔒 locked (M53).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class CustomerAnalytics:
    """Aggregates customer spend."""

    def __init__(self, customers: Optional[List[Dict[str, Any]]] = None) -> None:
        self._customers: List[Dict[str, Any]] = []
        for customer in customers or []:
            self.add(**customer)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CAN-0001: invalid decimal {value!r}") from exc

    def add(self, customer_id: str, total_spend: object) -> None:
        if not customer_id.strip():
            raise ValueError("CAN-0002: customer_id cannot be empty")
        self._customers.append({"customer_id": customer_id.strip(), "total_spend": self._dec(total_spend)})

    def average_spend(self) -> Decimal:
        if not self._customers:
            return Decimal("0")
        total = sum((c["total_spend"] for c in self._customers), Decimal("0"))
        return total / len(self._customers)

    def top_customers(self, n: int = 3) -> List[Dict[str, str]]:
        if n < 0:
            raise ValueError("CAN-0003: n cannot be negative")
        ordered = sorted(self._customers, key=lambda c: c["total_spend"], reverse=True)
        return [{"customer_id": c["customer_id"], "total_spend": str(c["total_spend"])} for c in ordered[:n]]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_customers": len(self._customers),
            "average_spend": str(self.average_spend()),
            "top_customers": self.top_customers(),
        }

    def __len__(self) -> int:
        return len(self._customers)
