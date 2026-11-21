"""M38 Accounting — debit_note.

Purpose
-------
A debit note from a supplier (returns / adjustments). Postable to the ledger
as a reduction of accounts payable and cost of goods sold.

Boundary
--------
* Debit note data + posting only.

Code → tests/modules/m38_accounting/test_debit_note.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine
from modules.m38_accounting.journal_entry import JournalEntry, JournalLine
from modules.m38_accounting.ledger import Ledger


class DebitNote:
    """A supplier debit note."""

    def __init__(
        self,
        amount: object,
        *,
        supplier_id: str,
        business_line: str = "veg",
        reason: str = "",
        reference: str = "",
        on: Optional[dt.date] = None,
        note_id: Optional[str] = None,
    ) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("DN-0001: amount must be positive")
        if not supplier_id.strip():
            raise ValueError("DN-0002: supplier_id cannot be empty")
        self.note_id = note_id or uuid.uuid4().hex
        self.amount = amount_dec
        self.supplier_id = supplier_id.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.reason = reason
        self.reference = reference
        self.on = on or dt.date.today()

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"DN-0003: invalid decimal {value!r}") from exc

    def post(self, ledger: Ledger) -> JournalEntry:
        entry = JournalEntry(
            f"debit note {self.reference}".strip(),
            [
                JournalLine("2000", debit=self.amount),
                JournalLine("5000", credit=self.amount),
            ],
            on=self.on,
        )
        ledger.post(entry)
        return entry

    def to_dict(self) -> Dict[str, Any]:
        return {
            "note_id": self.note_id,
            "amount": str(self.amount),
            "supplier_id": self.supplier_id,
            "business_line": self.business_line,
            "reason": self.reason,
            "reference": self.reference,
            "on": self.on.isoformat(),
        }
