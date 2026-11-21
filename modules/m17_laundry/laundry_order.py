"""M17 Laundry Operations — laundry_order.

Purpose
-------
A laundry order holding garments and a workflow status.

Boundary
--------
* Order data. Workflow stages live in M25.

Code → tests/modules/m17_laundry/test_laundry_order.py · 🔒 locked (M17).
"""

from __future__ import annotations

import uuid
from typing import List, Optional

from modules.m17_laundry.garment_item import GarmentItem

_VALID_STATUS = {"received", "washing", "drying", "ironing", "ready", "delivered"}


class LaundryOrder:
    def __init__(self, order_id: Optional[str], customer_id: str, *, status: str = "received", items: Optional[List[GarmentItem]] = None) -> None:
        if not customer_id.strip():
            raise ValueError("LO-0001: customer_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"LO-0002: invalid status {status!r}")
        self.order_id = order_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.status = status
        self.items: List[GarmentItem] = []
        for item in items or []:
            self.add_item(item)

    def add_item(self, item: GarmentItem) -> None:
        self.items.append(item)

    def set_status(self, status: str) -> None:
        if status not in _VALID_STATUS:
            raise ValueError(f"LO-0003: invalid status {status!r}")
        self.status = status

    @property
    def item_count(self) -> int:
        return len(self.items)

    def to_dict(self) -> dict:
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "status": self.status,
            "item_count": self.item_count,
        }
