"""M53 Analytics — inventory_analytics.

Purpose
-------
Inventory metrics: total stock value and low-stock detection.

Boundary
--------
* Aggregation + thresholds only. Stock movement lives in M09.

Code → tests/modules/m53_analytics/test_inventory_analytics.py · 🔒 locked (M53).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class InventoryAnalytics:
    """Aggregates inventory items."""

    def __init__(self, items: Optional[List[Dict[str, Any]]] = None) -> None:
        self._items: List[Dict[str, Any]] = []
        for item in items or []:
            self.add(**item)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"IAN-0001: invalid decimal {value!r}") from exc

    def add(self, item_id: str, quantity: object, unit_cost: object, reorder_level: object = "0") -> None:
        if not item_id:
            raise ValueError("IAN-0002: item_id cannot be empty")
        self._items.append(
            {
                "item_id": item_id,
                "quantity": self._dec(quantity),
                "unit_cost": self._dec(unit_cost),
                "reorder_level": self._dec(reorder_level),
            }
        )

    def total_value(self) -> Decimal:
        return sum((item["quantity"] * item["unit_cost"] for item in self._items), Decimal("0"))

    def low_stock(self) -> List[str]:
        return [item["item_id"] for item in self._items if item["quantity"] <= item["reorder_level"]]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_value": str(self.total_value()),
            "count": len(self._items),
            "low_stock": self.low_stock(),
        }

    def __len__(self) -> int:
        return len(self._items)
