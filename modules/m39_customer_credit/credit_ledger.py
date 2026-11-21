"""M39 Customer Credit — credit_ledger.

Purpose
-------
Per-customer credit (udhaar) ledger: credit sales increase the amount owed,
payments decrease it.

Boundary
--------
* Credit balance + entries only.

Code → tests/modules/m39_customer_credit/test_credit_ledger.py · 🔒 locked (M39).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")
_ENTRY_TYPES = {"credit", "payment", "adjustment"}


class CreditEntry:
    """One credit ledger movement."""

    def __init__(
        self,
        customer_id: str,
        amount: object,
        entry_type: str,
        *,
        reference: str = "",
        on: Optional[dt.date] = None,
        entry_id: Optional[str] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("CLG-0001: customer_id cannot be empty")
        if entry_type not in _ENTRY_TYPES:
            raise ValueError(f"CLG-0002: invalid entry_type {entry_type!r}")
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CLG-0003: amount must be positive")
        self.entry_id = entry_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.amount = amount_dec
        self.entry_type = entry_type
        self.reference = reference
        self.on = on or dt.date.today()

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CLG-0004: invalid decimal {value!r}") from exc

    def to_dict(self) -> Dict[str, Any]:
        return {
            "entry_id": self.entry_id,
            "customer_id": self.customer_id,
            "amount": str(self.amount),
            "entry_type": self.entry_type,
            "reference": self.reference,
            "on": self.on.isoformat(),
        }


class CreditLedger:
    """Credit balances per customer."""

    def __init__(self) -> None:
        self._balances: Dict[str, Decimal] = {}
        self._entries: List[CreditEntry] = []

    def record_credit(self, customer_id: str, amount: object, *, reference: str = "", on: Optional[dt.date] = None) -> CreditEntry:
        entry = CreditEntry(customer_id, amount, "credit", reference=reference, on=on)
        self._entries.append(entry)
        self._balances[customer_id] = self._balances.get(customer_id, _ZERO) + entry.amount
        return entry

    def record_payment(self, customer_id: str, amount: object, *, reference: str = "", on: Optional[dt.date] = None) -> CreditEntry:
        entry = CreditEntry(customer_id, amount, "payment", reference=reference, on=on)
        self._entries.append(entry)
        self._balances[customer_id] = self._balances.get(customer_id, _ZERO) - entry.amount
        return entry

    def balance(self, customer_id: str) -> Decimal:
        return self._balances.get(customer_id, _ZERO)

    def entries(self, customer_id: Optional[str] = None) -> List[CreditEntry]:
        if customer_id is None:
            return list(self._entries)
        return [e for e in self._entries if e.customer_id == customer_id]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "balances": {cid: str(b) for cid, b in self._balances.items()},
            "entries": [e.to_dict() for e in self._entries],
        }

    def __len__(self) -> int:
        return len(self._entries)
