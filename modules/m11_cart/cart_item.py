"""M11 Cart — cart_item.

Purpose
-------
A cart line item: product, quantity, rate, and computed amount.

Boundary
--------
* Data + amount. Money/quantity use Decimal.

Code → tests/modules/m11_cart/test_cart_item.py · 🔒 locked (M11).
"""

from __future__ import annotations

import uuid
from decimal import Decimal
from typing import Any, Dict, Optional


class CartItem:
    def __init__(
        self,
        product_id: str,
        quantity: object,
        rate: object,
        *,
        item_id: Optional[str] = None,
        unit: str = "piece",
        name: Optional[str] = None,
    ) -> None:
        if not product_id.strip():
            raise ValueError("CI-0001: product_id cannot be empty")
        qty = Decimal(str(quantity))
        price = Decimal(str(rate))
        if qty < 0 or price < 0:
            raise ValueError("CI-0002: quantity and rate must be >= 0")
        self.item_id = item_id or uuid.uuid4().hex
        self.product_id = product_id.strip()
        self.quantity = qty
        self.rate = price
        self.unit = unit
        self.name = name.strip() if name else None
        self.amount = (qty * price).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item_id": self.item_id,
            "product_id": self.product_id,
            "name": self.name,
            "quantity": str(self.quantity),
            "rate": str(self.rate),
            "amount": str(self.amount),
        }
