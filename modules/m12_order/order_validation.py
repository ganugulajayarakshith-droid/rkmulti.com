"""M12 Order Management — order_validation.

Purpose
-------
Validates an order before confirmation (items present, positive
quantities, and optional stock availability).

Boundary
--------
* Validation only. Quantity uses Decimal.

Code → tests/modules/m12_order/test_order_validation.py · 🔒 locked (M12).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional

from modules.m09_inventory.inventory_manager import InventoryManager
from modules.m12_order.order import Order


@dataclass
class ValidationResult:
    ok: bool
    errors: List[str] = field(default_factory=list)


class OrderValidation:
    def __init__(self, inventory: Optional[InventoryManager] = None) -> None:
        self.inventory = inventory

    def validate(self, order: Order) -> ValidationResult:
        errors: List[str] = []
        if order.item_count == 0:
            errors.append("OV-0001: order has no items")
        for item in order.items:
            if item.quantity <= 0:
                errors.append(f"OV-0002: non-positive quantity for {item.product_id}")
            if self.inventory and not self.inventory.is_available(item.product_id, item.quantity):
                errors.append(f"OV-0003: insufficient stock for {item.product_id}")
        return ValidationResult(ok=not errors, errors=errors)
