"""M39 Customer Credit — credit_limit.

Purpose
-------
A customer's credit limit and how much of it has been used, with availability
checks.

Boundary
--------
* Limit + usage math only.

Code → tests/modules/m39_customer_credit/test_credit_limit.py · 🔒 locked (M39).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_ZERO = Decimal("0")


class CreditLimit:
    """Credit limit and used amount for one customer."""

    def __init__(self, customer_id: str, limit: object) -> None:
        if not customer_id.strip():
            raise ValueError("CLM-0001: customer_id cannot be empty")
        limit_dec = self._dec(limit)
        if limit_dec < 0:
            raise ValueError("CLM-0002: limit cannot be negative")
        self.customer_id = customer_id.strip()
        self.limit = limit_dec
        self.used = _ZERO

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CLM-0003: invalid decimal {value!r}") from exc

    def set_limit(self, limit: object) -> None:
        limit_dec = self._dec(limit)
        if limit_dec < self.used:
            raise ValueError("CLM-0004: limit cannot be below used amount")
        self.limit = limit_dec

    def available(self) -> Decimal:
        return self.limit - self.used

    def can_allow(self, amount: object) -> bool:
        return self._dec(amount) <= self.available()

    def increase_used(self, amount: object) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CLM-0005: amount must be positive")
        if amount_dec > self.available():
            raise ValueError("CLM-0006: exceeds available credit")
        self.used += amount_dec

    def decrease_used(self, amount: object) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CLM-0005: amount must be positive")
        self.used = max(self.used - amount_dec, _ZERO)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "limit": str(self.limit),
            "used": str(self.used),
            "available": str(self.available()),
        }
