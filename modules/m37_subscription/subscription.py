"""M37 Subscription — subscription.

Purpose
-------
A recurring order (weekly water cans, monthly laundry, daily milk, etc.) with
lifecycle status transitions.

Boundary
--------
* Subscription data + status transitions only.

Code → tests/modules/m37_subscription/test_subscription.py · 🔒 locked (M37).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine

_FREQUENCIES = {"daily", "weekly", "biweekly", "monthly"}
_STATUSES = {"active", "paused", "cancelled"}


class Subscription:
    """One recurring customer subscription."""

    def __init__(
        self,
        customer_id: str,
        product: str,
        business_line: str,
        quantity: object,
        unit: str,
        frequency: str,
        *,
        unit_price: Optional[object] = None,
        start_on: Optional[dt.date] = None,
        subscription_id: Optional[str] = None,
        status: str = "active",
    ) -> None:
        if not customer_id.strip():
            raise ValueError("SUB-0001: customer_id cannot be empty")
        if not product.strip():
            raise ValueError("SUB-0002: product cannot be empty")
        if frequency not in _FREQUENCIES:
            raise ValueError(f"SUB-0003: invalid frequency {frequency!r}")
        if status not in _STATUSES:
            raise ValueError(f"SUB-0004: invalid status {status!r}")
        try:
            qty = Decimal(str(quantity))
        except InvalidOperation as exc:
            raise ValueError(f"SUB-0005: invalid quantity {quantity!r}") from exc
        if qty <= 0:
            raise ValueError("SUB-0006: quantity must be positive")
        self.customer_id = customer_id.strip()
        self.product = product.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.quantity = qty
        self.unit = unit.strip() or "unit"
        self.frequency = frequency
        self.unit_price = self._dec(unit_price) if unit_price is not None else None
        self.start_on = start_on or dt.date.today()
        self.subscription_id = subscription_id or uuid.uuid4().hex
        self.status = status

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"SUB-0007: invalid unit_price {value!r}") from exc

    def cancel(self) -> None:
        self.status = "cancelled"

    def activate(self) -> None:
        self.status = "active"

    def pause(self) -> None:
        self.status = "paused"

    def resume(self) -> None:
        self.status = "active"

    def is_active(self) -> bool:
        return self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "subscription_id": self.subscription_id,
            "customer_id": self.customer_id,
            "product": self.product,
            "business_line": self.business_line,
            "quantity": str(self.quantity),
            "unit": self.unit,
            "frequency": self.frequency,
            "unit_price": str(self.unit_price) if self.unit_price is not None else None,
            "start_on": self.start_on.isoformat(),
            "status": self.status,
        }
