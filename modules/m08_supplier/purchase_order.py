"""M08 Supplier / Procurement — purchase_order.

Purpose
-------
Purchase order to a supplier with line items and status.

Boundary
--------
* Data + totals. Money uses Decimal.

Code → tests/modules/m08_supplier/test_purchase_order.py · 🔒 locked (M08).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from modules.m08_supplier.purchase_item import PurchaseItem

_VALID_STATUS = {"draft", "confirmed", "received", "cancelled"}

DateLike = Union[dt.date, str]


class PurchaseOrder:
    def __init__(
        self,
        order_id: str,
        supplier_id: str,
        *,
        order_date: Optional[DateLike] = None,
        status: str = "draft",
        items: Optional[List[PurchaseItem]] = None,
    ) -> None:
        if not order_id.strip():
            raise ValueError("PO-0001: order_id cannot be empty")
        if not supplier_id.strip():
            raise ValueError("PO-0002: supplier_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"PO-0003: invalid status {status!r}")
        self.order_id = order_id.strip()
        self.supplier_id = supplier_id.strip()
        self.order_date = order_date
        self.status = status
        self.items: List[PurchaseItem] = []
        for item in items or []:
            self.add_item(item)

    def add_item(self, item: PurchaseItem) -> None:
        self.items.append(item)

    @property
    def total(self) -> Decimal:
        return sum((i.amount for i in self.items), Decimal("0")).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "order_id": self.order_id,
            "supplier_id": self.supplier_id,
            "order_date": self.order_date,
            "status": self.status,
            "total": str(self.total),
            "item_count": len(self.items),
        }
