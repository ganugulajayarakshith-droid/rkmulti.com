"""M11 Cart — ai_cart.

Purpose
-------
An AI-suggested cart ("Life Needs → One AI Plan") that requires customer
confirmation before it becomes an order.

Boundary
--------
* Suggested-cart data + confirmation flag. Money uses Decimal.

Code → tests/modules/m11_cart/test_ai_cart.py · 🔒 locked (M11).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import List, Optional

from modules.m11_cart.cart_item import CartItem


class AICart:
    def __init__(self, cart_id: Optional[str] = None, customer_id: Optional[str] = None) -> None:
        self.cart_id = cart_id or uuid.uuid4().hex
        self.customer_id = customer_id
        self.items: List[CartItem] = []
        self.confirmed = False
        self.suggestion_reason = ""

    def add_item(self, item: CartItem) -> None:
        self.items.append(item)

    def total(self) -> Decimal:
        return sum((i.amount for i in self.items), Decimal("0")).quantize(Decimal("0.01"))

    def confirm(self) -> None:
        self.confirmed = True

    @property
    def is_confirmed(self) -> bool:
        return self.confirmed

    def __len__(self) -> int:
        return len(self.items)
