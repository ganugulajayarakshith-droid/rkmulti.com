"""M09 Inventory — stock_reservation.

Purpose
-------
Reserves stock against a reference (e.g. order) and releases it later,
optionally checking availability against an InventoryManager.

Boundary
--------
* Reservation logic. Quantity uses Decimal.

Code → tests/modules/m09_inventory/test_stock_reservation.py · 🔒 locked (M09).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, List, Optional

from modules.m09_inventory.inventory_manager import InventoryManager


class StockReservation:
    def __init__(self, inventory: Optional[InventoryManager] = None) -> None:
        self.inventory = inventory
        self._reservations: Dict[str, Dict[str, Decimal]] = {}

    def reserve(self, product_id: str, quantity: object, reference: str) -> bool:
        value = Decimal(str(quantity))
        if value <= 0:
            raise ValueError("RES-0001: quantity must be > 0")
        if self.inventory is not None:
            available = self.inventory.get_level(product_id) - self.reserved(product_id)
            if value > available:
                return False
        self._reservations.setdefault(product_id, {})[reference] = value
        return True

    def release(self, reference: str) -> Decimal:
        released = Decimal("0")
        for product_id in list(self._reservations):
            refs = self._reservations[product_id]
            if reference in refs:
                released += refs.pop(reference)
            if not refs:
                del self._reservations[product_id]
        return released

    def reserved(self, product_id: str) -> Decimal:
        return sum(self._reservations.get(product_id, {}).values(), Decimal("0"))

    def references_for(self, product_id: str) -> List[str]:
        return list(self._reservations.get(product_id, {}))
