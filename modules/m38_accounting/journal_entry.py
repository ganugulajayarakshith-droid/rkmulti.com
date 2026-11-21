"""M38 Accounting — journal_entry.

Purpose
-------
A double-entry journal entry: a memo, a date, and balanced debit/credit lines.

Boundary
--------
* Journal data + balance validation only. Posting lives in ledger.

Code → tests/modules/m38_accounting/test_journal_entry.py · 🔒 locked (M38).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")


class JournalLine:
    """One debit or credit line for an account."""

    def __init__(self, account_code: str, debit: object = "0", credit: object = "0") -> None:
        if not account_code.strip():
            raise ValueError("JE-0001: account_code cannot be empty")
        debit_dec = self._dec(debit)
        credit_dec = self._dec(credit)
        if debit_dec < 0 or credit_dec < 0:
            raise ValueError("JE-0002: debit/credit cannot be negative")
        if debit_dec > 0 and credit_dec > 0:
            raise ValueError("JE-0003: a line cannot be both debit and credit")
        if debit_dec == 0 and credit_dec == 0:
            raise ValueError("JE-0004: a line must have a non-zero amount")
        self.account_code = account_code.strip()
        self.debit = debit_dec
        self.credit = credit_dec

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"JE-0005: invalid decimal {value!r}") from exc

    @property
    def is_debit(self) -> bool:
        return self.debit > 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "account_code": self.account_code,
            "debit": str(self.debit),
            "credit": str(self.credit),
        }


class JournalEntry:
    """A balanced collection of journal lines."""

    def __init__(
        self,
        memo: str,
        lines: List[JournalLine],
        *,
        entry_id: Optional[str] = None,
        on: Optional[dt.date] = None,
    ) -> None:
        if not lines:
            raise ValueError("JE-0006: journal entry needs at least one line")
        total_debit = sum((line.debit for line in lines), _ZERO)
        total_credit = sum((line.credit for line in lines), _ZERO)
        if total_debit != total_credit:
            raise ValueError("JE-0007: journal entry is not balanced")
        self.entry_id = entry_id or uuid.uuid4().hex
        self.memo = memo.strip()
        self.lines = list(lines)
        self.on = on or dt.date.today()

    @property
    def total_debit(self) -> Decimal:
        return sum((line.debit for line in self.lines), _ZERO)

    @property
    def total_credit(self) -> Decimal:
        return sum((line.credit for line in self.lines), _ZERO)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "entry_id": self.entry_id,
            "memo": self.memo,
            "on": self.on.isoformat(),
            "total_debit": str(self.total_debit),
            "total_credit": str(self.total_credit),
            "lines": [line.to_dict() for line in self.lines],
        }
