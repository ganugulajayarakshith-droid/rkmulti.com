"""M65 Restaurant — kitchen_order (KOT).

Purpose
-------
A kitchen order ticket: which restaurant it belongs to, the ordered items, and
the current preparation stage. Stages advance one step at a time.
"""

from __future__ import annotations

import time
import uuid
from decimal import Decimal
from typing import Any, Dict, List, Optional

from modules.m65_restaurant.kot_status import KotStatus, next_statuses


class KotItem:
    def __init__(self, menu_item_id: str, name: str, quantity: object, price: object) -> None:
        if not menu_item_id.strip():
            raise ValueError("KOT-0007: menu_item_id cannot be empty")
        if not name.strip():
            raise ValueError("KOT-0008: name cannot be empty")
        qty = Decimal(str(quantity))
        price_dec = Decimal(str(price))
        if qty <= 0:
            raise ValueError("KOT-0009: quantity must be > 0")
        if price_dec < 0:
            raise ValueError("KOT-0010: price cannot be negative")
        self.menu_item_id = menu_item_id.strip()
        self.name = name.strip()
        self.quantity = qty
        self.price = price_dec.quantize(Decimal("0.01"))
        self.amount = (qty * self.price).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "menu_item_id": self.menu_item_id,
            "name": self.name,
            "quantity": str(self.quantity),
            "price": str(self.price),
            "amount": str(self.amount),
        }


class KitchenOrder:
    def __init__(
        self,
        kot_id: Optional[str],
        restaurant_id: str,
        *,
        items: Optional[List[object]] = None,
        status: str = "new",
        created_at: Optional[float] = None,
    ) -> None:
        if not restaurant_id.strip():
            raise ValueError("KOT-0002: restaurant_id cannot be empty")
        self.kot_id = kot_id or uuid.uuid4().hex
        self.restaurant_id = restaurant_id.strip()
        self.status = KotStatus.parse(status).value
        self.items: List[KotItem] = []
        for item in items or []:
            self.add_item(item)
        self.created_at = created_at if created_at is not None else time.time()

    def add_item(self, item: object) -> None:
        if isinstance(item, dict):
            item = KotItem(item["menu_item_id"], item["name"], item["quantity"], item["price"])
        self.items.append(item)  # type: ignore[arg-type]

    @property
    def item_count(self) -> int:
        return len(self.items)

    @property
    def is_active(self) -> bool:
        return self.status != KotStatus.DELIVERED.value

    def set_status(self, status: str) -> None:
        self.status = KotStatus.parse(status).value

    def advance(self) -> "KitchenOrder":
        following = next_statuses(self.status)
        if not following:
            raise ValueError("KOT-0004: cannot advance beyond delivered")
        self.status = following[0]
        return self

    def to_dict(self) -> Dict[str, Any]:
        return {
            "kot_id": self.kot_id,
            "restaurant_id": self.restaurant_id,
            "status": self.status,
            "is_active": self.is_active,
            "items": [it.to_dict() for it in self.items],
            "item_count": self.item_count,
            "created_at": self.created_at,
        }
