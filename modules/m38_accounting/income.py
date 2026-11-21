"""M38 Accounting — income.

Purpose
-------
An income record (sale/revenue) tagged to a business line, postable to the
ledger as a debit to cash and a credit to an income account.

Boundary
--------
* Income data + posting only.

Code → tests/modules/m38_accounting/test_income.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine
from modules.m38_accounting.journal_entry import JournalEntry, JournalLine
from modules.m38_accounting.ledger import Ledger


class Income:
    """A single income/revenue record."""

    def __init__(
        self,
        amount: object,
        *,
        business_line: str = "veg",
        account_code: str = "4000",
        on: Optional[dt.date] = None,
        reference: str = "",
        income_id: Optional[str] = None,
    ) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("IN-0001: amount must be positive")
        if not account_code.strip():
            raise ValueError("IN-0002: account_code cannot be empty")
        self.income_id = income_id or uuid.uuid4().hex
        self.amount = amount_dec
        self.business_line = BusinessLine.parse(business_line).value
        self.account_code = account_code.strip()
        self.on = on or dt.date.today()
        self.reference = reference

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"IN-0003: invalid decimal {value!r}") from exc

    def post(self, ledger: Ledger) -> JournalEntry:
        entry = JournalEntry(
            f"income {self.reference}".strip(),
            [
                JournalLine("1000", debit=self.amount),
                JournalLine(self.account_code, credit=self.amount),
            ],
            on=self.on,
        )
        ledger.post(entry)
        return entry

    def to_dict(self) -> Dict[str, Any]:
        return {
            "income_id": self.income_id,
            "amount": str(self.amount),
            "business_line": self.business_line,
            "account_code": self.account_code,
            "on": self.on.isoformat(),
            "reference": self.reference,
        }
