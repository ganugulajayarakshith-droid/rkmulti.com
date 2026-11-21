"""M46 Premises — storage_zone.

Purpose
-------
A storage zone with capacity and current stock, enforcing capacity limits on
stock movements (ambient / cold / frozen).

Boundary
--------
* Capacity + stock tracking only. Physical movement lives in Inventory (M09).

Code → tests/modules/m46_premises/test_storage_zone.py · 🔒 locked (M46).
"""

from __future__ import annotations

import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

_ZONE_TYPES = {"ambient", "cold", "frozen"}


class StorageZone:
    """A capacity-bounded storage zone."""

    def __init__(self, name: str, zone_type: str, capacity: object) -> None:
        if not name.strip():
            raise ValueError("STZ-0001: name cannot be empty")
        if zone_type not in _ZONE_TYPES:
            raise ValueError(f"STZ-0002: invalid zone_type {zone_type!r}")
        capacity_dec = self._dec(capacity)
        if capacity_dec <= 0:
            raise ValueError("STZ-0003: capacity must be positive")
        self.zone_id = uuid.uuid4().hex
        self.name = name.strip()
        self.zone_type = zone_type
        self.capacity = capacity_dec
        self._items: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"STZ-0004: invalid decimal {value!r}") from exc

    @property
    def stored_quantity(self) -> Decimal:
        return sum((self._dec(item["quantity"]) for item in self._items), Decimal("0"))

    @property
    def free_capacity(self) -> Decimal:
        return self.capacity - self.stored_quantity

    def add_item(self, item_id: str, quantity: object) -> None:
        qty = self._dec(quantity)
        if qty <= 0:
            raise ValueError("STZ-0005: quantity must be positive")
        if qty > self.free_capacity:
            raise ValueError("STZ-0006: exceeds free capacity")
        self._items.append({"item_id": item_id, "quantity": str(qty)})

    def remove_item(self, item_id: str, quantity: object) -> None:
        qty = self._dec(quantity)
        if qty <= 0:
            raise ValueError("STZ-0005: quantity must be positive")
        found = next((item for item in self._items if item["item_id"] == item_id), None)
        if found is None or self._dec(found["quantity"]) < qty:
            raise ValueError("STZ-0007: insufficient stored quantity")
        remaining = self._dec(found["quantity"]) - qty
        if remaining == 0:
            self._items.remove(found)
        else:
            found["quantity"] = str(remaining)

    def items(self) -> List[Dict[str, str]]:
        return [{"item_id": item["item_id"], "quantity": item["quantity"]} for item in self._items]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "zone_id": self.zone_id,
            "name": self.name,
            "zone_type": self.zone_type,
            "capacity": str(self.capacity),
            "stored_quantity": str(self.stored_quantity),
            "free_capacity": str(self.free_capacity),
            "items": self.items(),
        }

    def __len__(self) -> int:
        return len(self._items)
