"""M05 Product Catalog — product_availability.

Purpose
-------
Availability reference for a product (available flag, on-hand quantity,
restock level). Stock logic lives in M09.

Boundary
--------
* Data/reference only. Quantity uses Decimal.

Code → tests/modules/m05_catalog/test_product_availability.py · 🔒 locked (M05).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class ProductAvailability:
    def __init__(
        self,
        product_id: str,
        *,
        is_available: bool = True,
        quantity_on_hand: object = Decimal("0"),
        restock_level: Optional[object] = None,
    ) -> None:
        if not product_id.strip():
            raise ValueError("AVAIL-0001: product_id cannot be empty")
        quantity = Decimal(str(quantity_on_hand))
        if quantity < 0:
            raise ValueError("AVAIL-0002: quantity_on_hand cannot be negative")
        self.product_id = product_id.strip()
        self.is_available = is_available
        self.quantity_on_hand = quantity
        self.restock_level = (
            Decimal(str(restock_level)) if restock_level is not None else None
        )

    @property
    def below_restock_level(self) -> bool:
        if self.restock_level is None:
            return False
        return self.quantity_on_hand <= self.restock_level

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product_id": self.product_id,
            "is_available": self.is_available,
            "quantity_on_hand": str(self.quantity_on_hand),
            "restock_level": str(self.restock_level) if self.restock_level is not None else None,
        }
