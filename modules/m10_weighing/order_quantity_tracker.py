"""M10 Weighing — order_quantity_tracker.

Purpose
-------
Tracks ordered / actual / billed quantities per order item, so the
difference is always visible (weigh 2.2 kg vs ordered 2.0 kg).

Boundary
--------
* Quantity tracking. Quantity uses Decimal.

Code → tests/modules/m10_weighing/test_order_quantity_tracker.py · 🔒 locked (M10).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class OrderQuantityTracker:
    def __init__(self) -> None:
        self._ordered: Dict[str, Decimal] = {}
        self._actual: Dict[str, Decimal] = {}
        self._billed: Dict[str, Decimal] = {}

    def set_ordered(self, item_ref: str, quantity: object) -> None:
        self._ordered[item_ref] = Decimal(str(quantity))

    def set_actual(self, item_ref: str, quantity: object) -> None:
        self._actual[item_ref] = Decimal(str(quantity))

    def set_billed(self, item_ref: str, quantity: object) -> None:
        self._billed[item_ref] = Decimal(str(quantity))

    def billable(self, item_ref: str) -> Decimal:
        return self._actual.get(item_ref, self._ordered.get(item_ref, Decimal("0")))

    def summary(self, item_ref: str) -> Dict[str, Any]:
        return {
            "ordered": str(self._ordered.get(item_ref, Decimal("0"))),
            "actual": str(self._actual.get(item_ref, Decimal("0"))),
            "billed": str(self._billed.get(item_ref, Decimal("0"))),
            "billable": str(self.billable(item_ref)),
        }

    def variance(self, item_ref: str) -> Decimal:
        return self.billable(item_ref) - self._ordered.get(item_ref, Decimal("0"))

    def __len__(self) -> int:
        return len(self._ordered)
