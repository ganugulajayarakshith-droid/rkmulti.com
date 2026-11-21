"""M08 Supplier / Procurement — purchase_return.

Purpose
-------
Return of purchased goods to a supplier with a reason and refund total.

Boundary
--------
* Data + totals. Money uses Decimal.

Code → tests/modules/m08_supplier/test_purchase_return.py · 🔒 locked (M08).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from modules.m08_supplier.purchase_item import PurchaseItem

DateLike = Union[dt.date, str]


class PurchaseReturn:
    def __init__(
        self,
        return_id: str,
        purchase_id: str,
        supplier_id: str,
        *,
        reason: str = "",
        date: Optional[DateLike] = None,
        items: Optional[List[PurchaseItem]] = None,
    ) -> None:
        if not return_id.strip():
            raise ValueError("RET-0001: return_id cannot be empty")
        if not purchase_id.strip():
            raise ValueError("RET-0002: purchase_id cannot be empty")
        if not supplier_id.strip():
            raise ValueError("RET-0003: supplier_id cannot be empty")
        self.return_id = return_id.strip()
        self.purchase_id = purchase_id.strip()
        self.supplier_id = supplier_id.strip()
        self.reason = reason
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
            "return_id": self.return_id,
            "purchase_id": self.purchase_id,
            "supplier_id": self.supplier_id,
            "reason": self.reason,
            "total": str(self.total),
            "item_count": len(self.items),
        }
