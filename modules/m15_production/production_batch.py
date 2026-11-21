"""M15 Production & Processing — production_batch.

Purpose
-------
A production batch linked to a production order with input quantity.

Boundary
--------
* Production data. Quantity uses Decimal.

Code → tests/modules/m15_production/test_production_batch.py · 🔒 locked (M15).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_STATUS = {"planned", "processing", "completed", "failed"}


class ProductionBatch:
    def __init__(self, batch_id: str, production_order_id: str, *, input_quantity: object, status: str = "planned") -> None:
        if not batch_id.strip():
            raise ValueError("PB-0001: batch_id cannot be empty")
        if not production_order_id.strip():
            raise ValueError("PB-0002: production_order_id cannot be empty")
        value = Decimal(str(input_quantity))
        if value <= 0:
            raise ValueError("PB-0003: input_quantity must be > 0")
        if status not in _VALID_STATUS:
            raise ValueError(f"PB-0004: invalid status {status!r}")
        self.batch_id = batch_id.strip()
        self.production_order_id = production_order_id.strip()
        self.input_quantity = value
        self.status = status

    def set_status(self, status: str) -> None:
        if status not in _VALID_STATUS:
            raise ValueError(f"PB-0005: invalid status {status!r}")
        self.status = status

    def to_dict(self) -> Dict[str, Any]:
        return {
            "batch_id": self.batch_id,
            "production_order_id": self.production_order_id,
            "input_quantity": str(self.input_quantity),
            "status": self.status,
        }
