"""M46 Premises — lease_rent.

Purpose
-------
Tracks a premises lease: monthly rent, security deposit, rent payments, and
overdue calculation.

Boundary
--------
* Lease payment math only. No accounting posting (see M38).

Code → tests/modules/m46_premises/test_lease_rent.py · 🔒 locked (M46).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class LeaseRent:
    """A premises lease with payment tracking."""

    def __init__(
        self,
        premises_id: str,
        monthly_rent: object,
        *,
        security_deposit: object = "0",
        start_date: Optional[dt.date] = None,
    ) -> None:
        if not premises_id.strip():
            raise ValueError("LSE-0001: premises_id cannot be empty")
        rent = self._dec(monthly_rent)
        if rent <= 0:
            raise ValueError("LSE-0002: monthly_rent must be positive")
        self.premises_id = premises_id.strip()
        self.monthly_rent = rent
        self.security_deposit = self._dec(security_deposit)
        self.start_date = start_date or dt.date.today()
        self._payments: List[Dict[str, str]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"LSE-0003: invalid decimal {value!r}") from exc

    @property
    def paid_total(self) -> Decimal:
        return sum((self._dec(p["amount"]) for p in self._payments), Decimal("0"))

    def months_elapsed(self, on: dt.date) -> int:
        if on < self.start_date:
            raise ValueError("LSE-0004: date cannot be before start_date")
        months = (on.year - self.start_date.year) * 12 + (on.month - self.start_date.month)
        return max(0, months)

    def rent_due(self, on: dt.date) -> Decimal:
        return self.monthly_rent * self.months_elapsed(on)

    def outstanding(self, on: dt.date) -> Decimal:
        return self.rent_due(on) - self.paid_total

    def record_payment(self, amount: object, *, on: Optional[dt.date] = None) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("LSE-0005: amount must be positive")
        self._payments.append({"amount": str(amount_dec), "on": (on or dt.date.today()).isoformat()})

    def payments(self) -> List[Dict[str, str]]:
        return list(self._payments)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "premises_id": self.premises_id,
            "monthly_rent": str(self.monthly_rent),
            "security_deposit": str(self.security_deposit),
            "start_date": self.start_date.isoformat(),
            "paid_total": str(self.paid_total),
            "payments": self.payments(),
        }

    def __len__(self) -> int:
        return len(self._payments)
