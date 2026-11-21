"""M14 Payment — payment_reconciliation.

Purpose
-------
Reconciles expected vs actual payment amounts, surfacing discrepancies.

Boundary
--------
* Reconciliation data. Money uses Decimal.

Code → tests/modules/m14_payment/test_payment_reconciliation.py · 🔒 locked (M14).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import List, Optional


@dataclass
class ReconciliationRecord:
    payment_id: str
    expected: Decimal
    actual: Decimal

    @property
    def difference(self) -> Decimal:
        return self.actual - self.expected

    @property
    def is_matched(self) -> bool:
        return self.difference == 0


class PaymentReconciliation:
    def __init__(self) -> None:
        self.records: List[ReconciliationRecord] = []

    def record(self, payment_id: str, expected: object, actual: object) -> ReconciliationRecord:
        rec = ReconciliationRecord(payment_id, Decimal(str(expected)), Decimal(str(actual)))
        self.records.append(rec)
        return rec

    def discrepancies(self) -> List[ReconciliationRecord]:
        return [r for r in self.records if not r.is_matched]

    def is_reconciled(self, payment_id: str) -> bool:
        for r in self.records:
            if r.payment_id == payment_id:
                return r.is_matched
        return False

    def __len__(self) -> int:
        return len(self.records)
