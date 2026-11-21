"""M15 Production & Processing — finished_goods.

Purpose
-------
Finished-goods stock produced by processing (output side).

Boundary
--------
* Finished-goods levels. Quantity uses Decimal.

Code → tests/modules/m15_production/test_finished_goods.py · 🔒 locked (M15).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict


class FinishedGoods:
    def __init__(self) -> None:
        self._levels: Dict[str, Decimal] = {}

    def add(self, product_id: str, quantity: object) -> Decimal:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("FG-0001: quantity must be >= 0")
        self._levels[product_id] = self.get_level(product_id) + value
        return self._levels[product_id]

    def remove(self, product_id: str, quantity: object) -> Decimal:
        value = Decimal(str(quantity))
        if value < 0:
            raise ValueError("FG-0002: quantity must be >= 0")
        current = self.get_level(product_id)
        if value > current:
            raise ValueError("FG-0003: insufficient finished goods")
        self._levels[product_id] = current - value
        return self._levels[product_id]

    def get_level(self, product_id: str) -> Decimal:
        return self._levels.get(product_id, Decimal("0"))

    def all_levels(self) -> Dict[str, Decimal]:
        return dict(self._levels)

    def __len__(self) -> int:
        return len(self._levels)
