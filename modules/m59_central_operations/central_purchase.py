"""M59 Central Operations — central_purchase.

Purpose
-------
A central purchase made by HQ on behalf of branches, with received stock
allocated back to branches. Reuses M08 Purchase/PurchaseItem.

Boundary
--------
* Data + allocation math. Money/quantity use Decimal.

Code → tests/modules/m59_central_operations/test_central_purchase.py · 🔒 locked (M59).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Any, Dict, Optional, Union

from modules.m08_supplier.purchase import Purchase
from modules.m08_supplier.purchase_item import PurchaseItem

DateLike = Union[dt.date, str]


class CentralPurchase:
    def __init__(self, purchase_id: str, supplier_id: str, *, date: Optional[DateLike] = None) -> None:
        self._purchase = Purchase(purchase_id, supplier_id, date=date)
        self._allocations: Dict[str, Dict[str, Decimal]] = {}

    def add_item(self, item: PurchaseItem) -> None:
        self._purchase.add_item(item)

    def purchased_quantity(self, product_id: str) -> Decimal:
        return sum(
            (item.quantity for item in self._purchase.items if item.product_id == product_id),
            Decimal("0"),
        )

    def allocate(self, product_id: str, branch_code: str, quantity: object) -> None:
        value = Decimal(str(quantity))
        if value <= 0:
            raise ValueError("CPU-0001: quantity must be > 0")
        if not branch_code.strip():
            raise ValueError("CPU-0002: branch_code cannot be empty")
        if self.allocated_quantity(product_id) + value > self.purchased_quantity(product_id):
            raise ValueError("CPU-0003: allocation exceeds purchased quantity")
        bucket = self._allocations.setdefault(product_id, {})
        bucket[branch_code.strip()] = bucket.get(branch_code.strip(), Decimal("0")) + value

    def allocated_quantity(self, product_id: str) -> Decimal:
        return sum(self._allocations.get(product_id, {}).values(), Decimal("0"))

    def unallocated_quantity(self, product_id: str) -> Decimal:
        return self.purchased_quantity(product_id) - self.allocated_quantity(product_id)

    def allocation_for(self, product_id: str) -> Dict[str, Decimal]:
        return dict(self._allocations.get(product_id, {}))

    @property
    def total(self) -> Decimal:
        return self._purchase.total

    @property
    def item_count(self) -> int:
        return len(self._purchase.items)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "purchase_id": self._purchase.purchase_id,
            "supplier_id": self._purchase.supplier_id,
            "date": self._purchase.date,
            "total": str(self.total),
            "allocations": {
                product_id: {branch: str(qty) for branch, qty in bucket.items()}
                for product_id, bucket in self._allocations.items()
            },
        }
