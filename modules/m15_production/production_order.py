"""M15 Production & Processing — production_order.

Purpose
-------
A production order (dehydration/packing) with quantity and status.

Boundary
--------
* Production data. Quantity uses Decimal.

Code → tests/modules/m15_production/test_production_order.py · 🔒 locked (M15).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_STATUS = {"planned", "in_progress", "completed", "cancelled"}


class ProductionOrder:
    def __init__(self, order_id: str, product_id: str, quantity: object, *, status: str = "planned") -> None:
        if not order_id.strip():
            raise ValueError("PRD-0001: order_id cannot be empty")
        if not product_id.strip():
            raise ValueError("PRD-0002: product_id cannot be empty")
        value = Decimal(str(quantity))
        if value <= 0:
            raise ValueError("PRD-0003: quantity must be > 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"PRD-0004: invalid status {status!r}")
        self.order_id = order_id.strip()
        self.product_id = product_id.strip()
        self.quantity = value
        self.status = status

    def set_status(self, status: str) -> None:
        if status not in _VALID_STATUS:
            raise ValueError(f"PRD-0005: invalid status {status!r}")
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "order_id": self.order_id,
            "product_id": self.product_id,
            "quantity": str(self.quantity),
            "status": self.status,
        }
