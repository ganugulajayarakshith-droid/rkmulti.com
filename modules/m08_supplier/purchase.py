"""M08 Supplier / Procurement — purchase.

Purpose
-------
A received purchase (goods physically received from a supplier) with
line items and total.

Boundary
--------
* Data + totals. Money uses Decimal.

Code → tests/modules/m08_supplier/test_purchase.py · 🔒 locked (M08).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from modules.m08_supplier.purchase_item import PurchaseItem

DateLike = Union[dt.date, str]


class Purchase:
    def __init__(
        self,
        purchase_id: str,
        supplier_id: str,
        *,
        purchase_order_id: Optional[str] = None,
        date: Optional[DateLike] = None,
        items: Optional[List[PurchaseItem]] = None,
    ) -> None:
        if not purchase_id.strip():
            raise ValueError("PUR-0001: purchase_id cannot be empty")
        if not supplier_id.strip():
            raise ValueError("PUR-0002: supplier_id cannot be empty")
        self.purchase_id = purchase_id.strip()
        self.supplier_id = supplier_id.strip()
        self.purchase_order_id = purchase_order_id
        self.date = date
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
            "purchase_id": self.purchase_id,
            "supplier_id": self.supplier_id,
            "purchase_order_id": self.purchase_order_id,
            "date": self.date,
            "total": str(self.total),
            "item_count": len(self.items),
        }
