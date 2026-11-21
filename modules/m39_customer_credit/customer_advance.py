"""M39 Customer Credit — customer_advance.

Purpose
-------
Advance payments from customers that can later be applied against invoices.

Boundary
--------
* Advance balance + application only.

Code → tests/modules/m39_customer_credit/test_customer_advance.py · 🔒 locked (M39).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")


class CustomerAdvance:
    """A customer's advance credit balance."""

    def __init__(self, customer_id: str) -> None:
        if not customer_id.strip():
            raise ValueError("CVA-0001: customer_id cannot be empty")
        self.customer_id = customer_id.strip()
        self._balance = _ZERO
        self._transactions: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CVA-0002: invalid decimal {value!r}") from exc

    def record_advance(self, amount: object, *, reference: str = "", on: Optional[dt.date] = None) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CVA-0003: amount must be positive")
        self._balance += amount_dec
        self._transactions.append(
            {"id": uuid.uuid4().hex, "type": "advance", "amount": str(amount_dec), "reference": reference, "on": (on or dt.date.today()).isoformat()}
        )

    def apply(self, amount: object, *, reference: str = "", on: Optional[dt.date] = None) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CVA-0003: amount must be positive")
        if amount_dec > self._balance:
            raise ValueError("CVA-0004: insufficient advance balance")
        self._balance -= amount_dec
        self._transactions.append(
            {"id": uuid.uuid4().hex, "type": "apply", "amount": str(amount_dec), "reference": reference, "on": (on or dt.date.today()).isoformat()}
        )

    @property
    def balance(self) -> Decimal:
        return self._balance

    def transactions(self) -> List[Dict[str, Any]]:
        return list(self._transactions)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "balance": str(self._balance),
            "transactions": list(self._transactions),
        }

    def __len__(self) -> int:
        return len(self._transactions)
