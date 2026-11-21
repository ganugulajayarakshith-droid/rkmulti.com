"""M09 Inventory — stock_tracker.

Purpose
-------
Records stock movements (in/out) and computes net quantity per product.

Boundary
--------
* Movement ledger. Quantity uses Decimal.

Code → tests/modules/m09_inventory/test_stock_tracker.py · 🔒 locked (M09).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List, Optional


@dataclass
class StockMovement:
    movement_type: str  # "in" | "out"
    product_id: str
    quantity: Decimal
    reference: Optional[str] = None
    timestamp: float = field(default_factory=time.time)
    movement_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class StockTracker:
    def __init__(self) -> None:
        self.movements: List[StockMovement] = []

    def record(self, movement_type: str, product_id: str, quantity: object, reference: Optional[str] = None) -> StockMovement:
        if movement_type not in ("in", "out"):
            raise ValueError("STK-0001: movement_type must be 'in' or 'out'")
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("STK-0002: quantity must be >= 0")
        movement = StockMovement(movement_type, product_id, value, reference)
        self.movements.append(movement)
        return movement

    def movements_for(self, product_id: str) -> List[StockMovement]:
        return [m for m in self.movements if m.product_id == product_id]

    def net_quantity(self, product_id: str) -> Decimal:
        total = Decimal("0")
        for m in self.movements_for(product_id):
            total += m.quantity if m.movement_type == "in" else -m.quantity
        return total

    def __len__(self) -> int:
        return len(self.movements)
