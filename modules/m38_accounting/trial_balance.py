"""M38 Accounting — trial_balance.

Purpose
-------
Derives a trial balance (per-account debit/credit totals) from the ledger and
checks that total debits equal total credits.

Boundary
--------
* Trial balance math only. Ledger owns posting.

Code → tests/modules/m38_accounting/test_trial_balance.py · 🔒 locked (M38).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict

from modules.m38_accounting.ledger import Ledger

_ZERO = Decimal("0")


class TrialBalance:
    """Per-account debit/credit totals from a ledger."""

    def __init__(self, ledger: Ledger) -> None:
        self.ledger = ledger

    def generate(self) -> Dict[str, Dict[str, str]]:
        totals: Dict[str, Dict[str, Decimal]] = {}
        for entry in self.ledger.entries():
            for line in entry.lines:
                account = totals.setdefault(line.account_code, {"debit": _ZERO, "credit": _ZERO})
                account["debit"] += line.debit
                account["credit"] += line.credit
        return {
            code: {"debit": str(v["debit"]), "credit": str(v["credit"])}
            for code, v in totals.items()
        }

    @property
    def is_balanced(self) -> bool:
        return self.ledger.total_debits() == self.ledger.total_credits()

    def to_dict(self) -> Dict[str, Any]:
        return {"accounts": self.generate(), "is_balanced": self.is_balanced}
