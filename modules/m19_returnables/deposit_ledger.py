"""M19 Returnable Assets — deposit_ledger.

Purpose
-------
Ledger of deposits collected and refunded for returnable assets.

Boundary
--------
* Ledger data + balances. Money uses Decimal.

Code → tests/modules/m19_returnables/test_deposit_ledger.py · 🔒 locked (M19).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List


@dataclass
class DepositEntry:
    entry_type: str  # "collect" | "refund"
    customer_id: str
    amount: Decimal
    timestamp: float = field(default_factory=time.time)
    entry_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class DepositLedger:
    def __init__(self) -> None:
        self.entries: List[DepositEntry] = []

    def collect(self, customer_id: str, amount: object) -> DepositEntry:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("DL-0001: amount must be >= 0")
        entry = DepositEntry("collect", customer_id, value)
        self.entries.append(entry)
        return entry

    def refund(self, customer_id: str, amount: object) -> DepositEntry:
        value = Decimal(str(amount))
        if value < 0:
            raise ValueError("DL-0002: amount must be >= 0")
        entry = DepositEntry("refund", customer_id, value)
        self.entries.append(entry)
        return entry

    def balance_for(self, customer_id: str) -> Decimal:
        total = Decimal("0")
        for e in self.entries:
            if e.customer_id == customer_id:
                total += e.amount if e.entry_type == "collect" else -e.amount
        return total

    def outstanding(self) -> Decimal:
        return sum((e.amount if e.entry_type == "collect" else -e.amount for e in self.entries), Decimal("0"))

    def __len__(self) -> int:
        return len(self.entries)
