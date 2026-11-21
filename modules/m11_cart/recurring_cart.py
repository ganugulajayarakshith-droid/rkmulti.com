"""M11 Cart — recurring_cart.

Purpose
-------
A reusable cart template for repeat orders (weekly veg basket, water).

Boundary
--------
* Template data + totals. Money uses Decimal.

Code → tests/modules/m11_cart/test_recurring_cart.py · 🔒 locked (M11).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import List, Optional

from modules.m11_cart.cart_item import CartItem


class RecurringCart:
    def __init__(
        self,
        recurring_id: Optional[str],
        customer_id: str,
        *,
        name: str = "",
        interval_days: int = 7,
        items: Optional[List[CartItem]] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("RC-0001: customer_id cannot be empty")
        if interval_days < 1:
            raise ValueError("RC-0002: interval_days must be >= 1")
        self.recurring_id = recurring_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.name = name
        self.interval_days = interval_days
        self.items: List[CartItem] = []
        for item in items or []:
            self.add_item(item)

    def add_item(self, item: CartItem) -> None:
        self.items.append(item)

    def remove_item(self, product_id: str) -> bool:
        for i, item in enumerate(self.items):
            if item.product_id == product_id:
                del self.items[i]
                return True
        return False

    def total(self) -> Decimal:
        return sum((i.amount for i in self.items), Decimal("0")).quantize(Decimal("0.01"))

    def __len__(self) -> int:
        return len(self.items)
