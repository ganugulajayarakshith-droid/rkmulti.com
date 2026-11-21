"""M38 Accounting — expense.

Purpose
-------
An expense record tagged to a business line, postable to the ledger as a debit
to an expense account and a credit to cash.

Boundary
--------
* Expense data + posting only.

Code → tests/modules/m38_accounting/test_expense.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine
from modules.m38_accounting.journal_entry import JournalEntry, JournalLine
from modules.m38_accounting.ledger import Ledger

CATEGORY_ACCOUNTS = {
    "rent": "6000",
    "salaries": "6100",
    "utilities": "6200",
    "cogs": "5000",
    "other": "6000",
}


class Expense:
    """A single expense record."""

    def __init__(
        self,
        amount: object,
        category: str = "other",
        *,
        business_line: str = "veg",
        account_code: Optional[str] = None,
        on: Optional[dt.date] = None,
        reference: str = "",
        expense_id: Optional[str] = None,
    ) -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("EX-0001: amount must be positive")
        if not category.strip():
            raise ValueError("EX-0002: category cannot be empty")
        self.expense_id = expense_id or uuid.uuid4().hex
        self.amount = amount_dec
        self.category = category.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.account_code = (account_code or CATEGORY_ACCOUNTS.get(self.category, "6000")).strip()
        self.on = on or dt.date.today()
        self.reference = reference

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"EX-0003: invalid decimal {value!r}") from exc

    def post(self, ledger: Ledger) -> JournalEntry:
        entry = JournalEntry(
            f"expense {self.category} {self.reference}".strip(),
            [
                JournalLine(self.account_code, debit=self.amount),
                JournalLine("1000", credit=self.amount),
            ],
            on=self.on,
        )
        ledger.post(entry)
        return entry

    def to_dict(self) -> Dict[str, Any]:
        return {
            "expense_id": self.expense_id,
            "amount": str(self.amount),
            "category": self.category,
            "business_line": self.business_line,
            "account_code": self.account_code,
            "on": self.on.isoformat(),
            "reference": self.reference,
        }
