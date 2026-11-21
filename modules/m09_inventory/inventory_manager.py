"""M09 Inventory — inventory_manager.

Purpose
-------
Central stock-level ledger: set/add/remove/adjust stock per product.

Boundary
--------
* Stock ownership (M09). Quantity uses Decimal.

Code → tests/modules/m09_inventory/test_inventory_manager.py · 🔒 locked (M09).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict


class InventoryManager:
    def __init__(self) -> None:
        self._levels: Dict[str, Decimal] = {}

    def set_stock(self, product_id: str, quantity: object) -> None:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("INV-0001: quantity must be >= 0")
        self._levels[product_id] = value

    def get_level(self, product_id: str) -> Decimal:
        return self._levels.get(product_id, Decimal("0"))

    def add_stock(self, product_id: str, quantity: object) -> Decimal:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("INV-0002: quantity must be >= 0")
        self._levels[product_id] = self.get_level(product_id) + value
        return self._levels[product_id]

    def remove_stock(self, product_id: str, quantity: object) -> Decimal:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("INV-0003: quantity must be >= 0")
        current = self.get_level(product_id)
        if value > current:
            raise ValueError("INV-0004: insufficient stock")
        self._levels[product_id] = current - value
        return self._levels[product_id]

    def adjust(self, product_id: str, delta: object) -> Decimal:
        value = Decimal(str(delta))
        current = self.get_level(product_id) + value
        if current < 0:
            raise ValueError("INV-0005: adjustment results in negative stock")
        self._levels[product_id] = current
        return current

    def is_available(self, product_id: str, quantity: object) -> bool:
        return self.get_level(product_id) >= Decimal(str(quantity))

    def all_levels(self) -> Dict[str, Decimal]:
        return dict(self._levels)

    def __len__(self) -> int:
        return len(self._levels)
