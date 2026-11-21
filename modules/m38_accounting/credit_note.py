"""M38 Accounting — credit_note.

Purpose
-------
A credit note issued to a customer (refund / return / adjustment). Postable to
the ledger as a reduction of sales and receivables.

Boundary
--------
* Credit note data + posting only.

Code → tests/modules/m38_accounting/test_credit_note.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine
from modules.m38_accounting.journal_entry import JournalEntry, JournalLine
from modules.m38_accounting.ledger import Ledger


class CreditNote:
    """A customer credit note."""

    def __init__(
        self,
        amount: object,
        *,
        customer_id: str,
        business_line: str = "veg",
        reason: str = "",
        reference: str = "",
        on: Optional[dt.date] = None,
        note_id: Optional[str] = None,
    ) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("CN-0001: amount must be positive")
        if not customer_id.strip():
            raise ValueError("CN-0002: customer_id cannot be empty")
        self.note_id = note_id or uuid.uuid4().hex
        self.amount = amount_dec
        self.customer_id = customer_id.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.reason = reason
        self.reference = reference
        self.on = on or dt.date.today()

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"CN-0003: invalid decimal {value!r}") from exc

    def post(self, ledger: Ledger) -> JournalEntry:
        entry = JournalEntry(
            f"credit note {self.reference}".strip(),
            [
                JournalLine("4000", debit=self.amount),
                JournalLine("1200", credit=self.amount),
            ],
            on=self.on,
        )
        ledger.post(entry)
        return entry

    def to_dict(self) -> Dict[str, Any]:
        return {
            "note_id": self.note_id,
            "amount": str(self.amount),
            "customer_id": self.customer_id,
            "business_line": self.business_line,
            "reason": self.reason,
            "reference": self.reference,
            "on": self.on.isoformat(),
        }
