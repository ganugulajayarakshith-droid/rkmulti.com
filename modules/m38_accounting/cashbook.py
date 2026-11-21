"""M38 Accounting — cashbook.

Purpose
-------
Tracks cash receipts and payments and reports the running cash balance.

Boundary
--------
* Cash movement data only. Posting to ledger lives in income/expense.

Code → tests/modules/m38_accounting/test_cashbook.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine

_ZERO = Decimal("0")
_ENTRY_TYPES = {"receipt", "payment"}


class CashbookEntry:
    """One cash receipt or payment."""

    def __init__(
        self,
        entry_type: str,
        amount: object,
        *,
        business_line: str = "veg",
        reference: str = "",
        on: Optional[dt.date] = None,
        entry_id: Optional[str] = None,
    ) -> None:
        if entry_type not in _ENTRY_TYPES:
            raise ValueError(f"CB-0001: invalid entry_type {entry_type!r}")
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CB-0002: amount must be positive")
        self.entry_id = entry_id or uuid.uuid4().hex
        self.entry_type = entry_type
        self.amount = amount_dec
        self.business_line = BusinessLine.parse(business_line).value
        self.reference = reference
        self.on = on or dt.date.today()

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CB-0003: invalid decimal {value!r}") from exc

    def to_dict(self) -> Dict[str, Any]:
        return {
            "entry_id": self.entry_id,
            "entry_type": self.entry_type,
            "amount": str(self.amount),
            "business_line": self.business_line,
            "reference": self.reference,
            "on": self.on.isoformat(),
        }


class Cashbook:
    """Running cash receipts and payments."""

    def __init__(self) -> None:
        self._entries: List[CashbookEntry] = []

    def record_receipt(
        self,
        amount: object,
        *,
        business_line: str = "veg",
        reference: str = "",
        on: Optional[dt.date] = None,
    ) -> CashbookEntry:
        entry = CashbookEntry("receipt", amount, business_line=business_line, reference=reference, on=on)
        self._entries.append(entry)
        return entry

    def record_payment(
        self,
        amount: object,
        *,
        business_line: str = "veg",
        reference: str = "",
        on: Optional[dt.date] = None,
    ) -> CashbookEntry:
        entry = CashbookEntry("payment", amount, business_line=business_line, reference=reference, on=on)
        self._entries.append(entry)
        return entry

    @property
    def receipts_total(self) -> Decimal:
        return sum((e.amount for e in self._entries if e.entry_type == "receipt"), _ZERO)

    @property
    def payments_total(self) -> Decimal:
        return sum((e.amount for e in self._entries if e.entry_type == "payment"), _ZERO)

    @property
    def balance(self) -> Decimal:
        return self.receipts_total - self.payments_total

    def entries(self) -> List[CashbookEntry]:
        return list(self._entries)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "receipts_total": str(self.receipts_total),
            "payments_total": str(self.payments_total),
            "balance": str(self.balance),
            "entries": [e.to_dict() for e in self._entries],
        }

    def __len__(self) -> int:
        return len(self._entries)
