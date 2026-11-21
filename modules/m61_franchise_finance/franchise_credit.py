"""M61 Franchise Finance — franchise_credit.

Purpose
-------
Franchisee outstanding-balance tracking (credit given by HO, payments received
by HO). Reuses M39 CreditLedger for the balance math.

Boundary
--------
* Credit balance + entries. Money uses Decimal.

Code → tests/modules/m61_franchise_finance/test_franchise_credit.py · 🔒 locked (M61).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List

from modules.m39_customer_credit.credit_ledger import CreditEntry, CreditLedger


class FranchiseCredit:
    def __init__(self, franchise_id: str) -> None:
        if not franchise_id.strip():
            raise ValueError("FCR-0001: franchise_id cannot be empty")
        self.franchise_id = franchise_id.strip()
        self._ledger = CreditLedger()

    def record_credit(self, amount: object, *, reference: str = "") -> CreditEntry:
        return self._ledger.record_credit(self.franchise_id, amount, reference=reference)

    def record_payment(self, amount: object, *, reference: str = "") -> CreditEntry:
        return self._ledger.record_payment(self.franchise_id, amount, reference=reference)

    def balance(self) -> Decimal:
        return self._ledger.balance(self.franchise_id)

    def entries(self) -> List[CreditEntry]:
        return self._ledger.entries(self.franchise_id)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "franchise_id": self.franchise_id,
            "balance": str(self.balance()),
            "entry_count": len(self.entries()),
        }
