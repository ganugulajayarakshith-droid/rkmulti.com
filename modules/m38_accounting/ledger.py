"""M38 Accounting — ledger.

Purpose
-------
The general ledger: posts journal entries (validating balanced amounts and
known account codes) and reports account balances.

Boundary
--------
* Posting + balance math only. Chart and journal entry live in their own files.

Code → tests/modules/m38_accounting/test_ledger.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from modules.m38_accounting.chart_of_accounts import ChartOfAccounts
from modules.m38_accounting.journal_entry import JournalEntry

_ZERO = Decimal("0")


class Ledger:
    """Posts and stores journal entries."""

    def __init__(self, chart: Optional[ChartOfAccounts] = None) -> None:
        self.chart = chart or ChartOfAccounts()
        self._entries: List[JournalEntry] = []

    def post(self, entry: JournalEntry) -> JournalEntry:
        if not isinstance(entry, JournalEntry):
            raise TypeError("LD-0001: expected JournalEntry")
        for line in entry.lines:
            if not self.chart.has(line.account_code):
                raise ValueError(f"LD-0002: unknown account code {line.account_code!r}")
        self._entries.append(entry)
        return entry

    def entries(self) -> List[JournalEntry]:
        return list(self._entries)

    def account_balance(self, account_code: str) -> Decimal:
        total = _ZERO
        for entry in self._entries:
            for line in entry.lines:
                if line.account_code == account_code:
                    total += line.debit - line.credit
        return total

    def total_debits(self) -> Decimal:
        return sum((entry.total_debit for entry in self._entries), _ZERO)

    def total_credits(self) -> Decimal:
        return sum((entry.total_credit for entry in self._entries), _ZERO)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "entries": [entry.to_dict() for entry in self._entries],
            "balances": {
                code: str(self.account_balance(code)) for code in self.chart.to_dict()
            },
        }

    def __len__(self) -> int:
        return len(self._entries)
