"""M65 Restaurant — menu_item.

Purpose
-------
A menu item belonging to a restaurant: identity, name, price, category, and
veg / availability flags.

Boundary
--------
* Data + light validation only. Money uses Decimal.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class MenuItem:
    def __init__(
        self,
        item_id: str,
        restaurant_id: str,
        name: str,
        price: object,
        *,
        category: Optional[str] = None,
        is_veg: bool = True,
        is_available: bool = True,
        position: int = 0,
    ) -> None:
        if not item_id.strip():
            raise ValueError("MEN-0001: item_id cannot be empty")
        if not restaurant_id.strip():
            raise ValueError("MEN-0002: restaurant_id cannot be empty")
        if not name.strip():
            raise ValueError("MEN-0003: name cannot be empty")
        price_dec = Decimal(str(price))
        if price_dec < 0:
            raise ValueError("MEN-0004: price cannot be negative")
        self.item_id = item_id.strip()
        self.restaurant_id = restaurant_id.strip()
        self.name = name.strip()
        self.price = price_dec.quantize(Decimal("0.01"))
        self.category = category
        self.is_veg = is_veg
        self.is_available = is_available
        self.position = position

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item_id": self.item_id,
            "restaurant_id": self.restaurant_id,
            "name": self.name,
            "price": str(self.price),
            "category": self.category,
            "is_veg": self.is_veg,
            "is_available": self.is_available,
        }
