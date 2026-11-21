"""M09 Inventory — stock_clearance.

Purpose
-------
Marks slow/near-expiry stock for clearance with a discount.

Boundary
--------
* Clearance data. Discount uses Decimal percent.

Code → tests/modules/m09_inventory/test_stock_clearance.py · 🔒 locked (M09).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict


class StockClearance:
    def __init__(self) -> None:
        self._clearance: Dict[str, Decimal] = {}
        self._reasons: Dict[str, str] = {}

    def mark_clearance(self, product_id: str, discount_percent: object, reason: str = "") -> None:
        value = Decimal(str(discount_percent))
        if not 0 <= value <= 100:
            raise ValueError("CLR-0001: discount must be between 0 and 100")
        self._clearance[product_id] = value
        self._reasons[product_id] = reason

    def is_on_clearance(self, product_id: str) -> bool:
        return product_id in self._clearance

    def get_discount(self, product_id: str) -> Decimal:
        return self._clearance.get(product_id, Decimal("0"))

    def reason(self, product_id: str) -> str:
        return self._reasons.get(product_id, "")

    def remove(self, product_id: str) -> bool:
        existed = product_id in self._clearance
        self._clearance.pop(product_id, None)
        self._reasons.pop(product_id, None)
        return existed

    def clearances(self) -> Dict[str, Decimal]:
        return dict(self._clearance)

    def __len__(self) -> int:
        return len(self._clearance)
