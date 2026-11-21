"""M11 Cart — cart.

Purpose
-------
A shopping cart holding line items with a total.

Boundary
--------
* Data + totals. Money uses Decimal.

Code → tests/modules/m11_cart/test_cart.py · 🔒 locked (M11).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import List, Optional

from modules.m11_cart.cart_item import CartItem


class Cart:
    def __init__(self, cart_id: Optional[str] = None, customer_id: Optional[str] = None) -> None:
        self.cart_id = cart_id or uuid.uuid4().hex
        self.customer_id = customer_id
        self.items: List[CartItem] = []

    def add_item(self, item: CartItem) -> None:
        existing = next((i for i in self.items if i.product_id == item.product_id), None)
        if existing is not None:
            existing.quantity += item.quantity
            existing.amount = (existing.quantity * existing.rate).quantize(Decimal("0.01"))
        else:
            self.items.append(item)

    def remove_item(self, product_id: str) -> bool:
        for i, item in enumerate(self.items):
            if item.product_id == product_id:
                del self.items[i]
                return True
        return False

    def clear(self) -> None:
        self.items = []

    def total(self) -> Decimal:
        return sum((i.amount for i in self.items), Decimal("0")).quantize(Decimal("0.01"))

    @property
    def is_empty(self) -> bool:
        return len(self.items) == 0

    def item_count(self) -> int:
        return len(self.items)

    def to_dict(self) -> dict:
        return {
            "cart_id": self.cart_id,
            "customer_id": self.customer_id,
            "total": str(self.total()),
            "item_count": self.item_count(),
        }
