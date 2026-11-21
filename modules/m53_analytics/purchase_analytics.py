"""M53 Analytics — purchase_analytics.

Purpose
-------
Purchase metrics: total purchases, count, and purchases by supplier.

Boundary
--------
* Aggregation only. Purchase records originate in M08.

Code → tests/modules/m53_analytics/test_purchase_analytics.py · 🔒 locked (M53).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List


class PurchaseAnalytics:
    """Aggregates purchase records."""

    def __init__(self) -> None:
        self._records: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PAN-0001: invalid decimal {value!r}") from exc

    def add(self, amount: object, supplier_id: str) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("PAN-0002: amount must be positive")
        self._records.append({"amount": amount_dec, "supplier_id": supplier_id.strip()})

    def total_purchases(self) -> Decimal:
        return sum((record["amount"] for record in self._records), Decimal("0"))

    def by_supplier(self) -> Dict[str, Decimal]:
        result: Dict[str, Decimal] = {}
        for record in self._records:
            result[record["supplier_id"]] = result.get(record["supplier_id"], Decimal("0")) + record["amount"]
        return result

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_purchases": str(self.total_purchases()),
            "count": len(self._records),
            "by_supplier": {k: str(v) for k, v in self.by_supplier().items()},
        }

    def __len__(self) -> int:
        return len(self._records)
