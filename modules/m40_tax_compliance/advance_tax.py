"""M40 Tax — advance_tax.

Purpose
-------
Advance tax installments with due dates and paid tracking.

Boundary
--------
* Installment data + totals only.

Code → tests/modules/m40_tax_compliance/test_advance_tax.py · 🔒 locked (M40).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")
_STATUSES = {"due", "paid"}


class AdvanceTaxInstallment:
    """One advance tax installment."""

    def __init__(
        self,
        period: str,
        due_on: dt.date,
        amount: object,
        *,
        status: str = "due",
        installment_id: Optional[str] = None,
    ) -> None:
        if not period.strip():
            raise ValueError("ADT-0001: period cannot be empty")
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("ADT-0002: amount must be positive")
        if status not in _STATUSES:
            raise ValueError(f"ADT-0003: invalid status {status!r}")
        self.installment_id = installment_id or uuid.uuid4().hex
        self.period = period.strip()
        self.due_on = due_on
        self.amount = amount_dec
        self.status = status

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"ADT-0004: invalid decimal {value!r}") from exc

    def mark_paid(self) -> None:
        self.status = "paid"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "installment_id": self.installment_id,
            "period": self.period,
            "due_on": self.due_on.isoformat(),
            "amount": str(self.amount),
            "status": self.status,
        }


class AdvanceTax:
    """Tracks advance tax installments."""

    def __init__(self) -> None:
        self._installments: List[AdvanceTaxInstallment] = []

    def add_installment(self, period: str, due_on: dt.date, amount: object) -> AdvanceTaxInstallment:
        installment = AdvanceTaxInstallment(period, due_on, amount)
        self._installments.append(installment)
        return installment

    def installments(self) -> List[AdvanceTaxInstallment]:
        return list(self._installments)

    @property
    def total_due(self) -> Decimal:
        return sum((i.amount for i in self._installments), _ZERO)

    @property
    def total_paid(self) -> Decimal:
        return sum((i.amount for i in self._installments if i.status == "paid"), _ZERO)

    @property
    def balance_due(self) -> Decimal:
        return self.total_due - self.total_paid

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_due": str(self.total_due),
            "total_paid": str(self.total_paid),
            "balance_due": str(self.balance_due),
            "installments": [i.to_dict() for i in self._installments],
        }

    def __len__(self) -> int:
        return len(self._installments)
