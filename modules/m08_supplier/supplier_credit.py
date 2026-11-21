"""M08 Supplier / Procurement — supplier_credit.

Purpose
-------
Supplier credit ledger: track credit extended and payments, exposing an
outstanding balance.

Boundary
--------
* Ledger data + balance. Money uses Decimal.

Code → tests/modules/m08_supplier/test_supplier_credit.py · 🔒 locked (M08).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any, Dict, List, Optional


@dataclass
class CreditEntry:
    entry_type: str  # "credit" | "payment"
    amount: Decimal
    timestamp: float = field(default_factory=time.time)
    entry_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class SupplierCredit:
    def __init__(self, supplier_id: str, *, opening_balance: object = Decimal("0")) -> None:
        if not supplier_id.strip():
            raise ValueError("SCR-0001: supplier_id cannot be empty")
        self.supplier_id = supplier_id.strip()
        self.opening_balance = Decimal(str(opening_balance))
        self.entries: List[CreditEntry] = []

    def add_credit(self, amount: object) -> CreditEntry:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("SCR-0002: amount must be >= 0")
        entry = CreditEntry("credit", value)
        self.entries.append(entry)
        return entry

    def add_payment(self, amount: object) -> CreditEntry:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("SCR-0003: amount must be >= 0")
        entry = CreditEntry("payment", value)
        self.entries.append(entry)
        return entry

    def outstanding(self) -> Decimal:
        balance = self.opening_balance
        for entry in self.entries:
            balance += entry.amount if entry.entry_type == "credit" else -entry.amount
        return balance

    def to_dict(self) -> Dict[str, Any]:
        return {
            "supplier_id": self.supplier_id,
            "opening_balance": str(self.opening_balance),
            "outstanding": str(self.outstanding()),
            "entry_count": len(self.entries),
        }
