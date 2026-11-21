"""M35 Offers — clearance_rule.

Purpose
-------
Conditions that flag stock for clearance (aged stock, near expiry, excess
quantity). clearance_offer uses these to generate discounts.

Boundary
--------
* Clearance condition data + evaluation only.

Code → tests/modules/m35_offers/test_clearance_rule.py · 🔒 locked (M35).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional


class ClearanceRule:
    """A named clearance condition."""

    def __init__(
        self,
        name: str,
        *,
        min_stock_age_days: Optional[int] = None,
        max_expiry_days: Optional[int] = None,
        min_quantity: Optional[object] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("CR-0001: name cannot be empty")
        self.name = name.strip()
        self.min_stock_age_days = min_stock_age_days
        self.max_expiry_days = max_expiry_days
        self.min_quantity = self._dec(min_quantity) if min_quantity is not None else None

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CR-0002: invalid decimal {value!r}") from exc

    def evaluate(
        self,
        *,
        stock_age_days: Optional[int] = None,
        expiry_days: Optional[int] = None,
        quantity: Optional[object] = None,
    ) -> bool:
        if self.min_stock_age_days is not None and (
            stock_age_days is None or stock_age_days < self.min_stock_age_days
        ):
            return False
        if self.max_expiry_days is not None and (
            expiry_days is None or expiry_days > self.max_expiry_days
        ):
            return False
        if self.min_quantity is not None and (
            quantity is None or self._dec(quantity) < self.min_quantity
        ):
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "min_stock_age_days": self.min_stock_age_days,
            "max_expiry_days": self.max_expiry_days,
            "min_quantity": str(self.min_quantity) if self.min_quantity is not None else None,
        }
