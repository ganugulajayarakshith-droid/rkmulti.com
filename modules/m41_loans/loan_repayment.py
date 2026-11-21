"""M41 Loans — loan_repayment.

Purpose
-------
Tracks loan principal repayments and the outstanding balance.

Boundary
--------
* Repayment balance math only.

Code → tests/modules/m41_loans/test_loan_repayment.py · 🔒 locked (M41).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_ZERO = Decimal("0")


class LoanRepayment:
    """Principal repaid vs outstanding for a loan."""

    def __init__(self, principal: object, *, repaid: object = "0") -> None:
        principal_dec = self._dec(principal)
        repaid_dec = self._dec(repaid)
        if principal_dec <= 0:
            raise ValueError("LRP-0001: principal must be positive")
        if repaid_dec < 0 or repaid_dec > principal_dec:
            raise ValueError("LRP-0002: repaid must be between 0 and principal")
        self.principal = principal_dec
        self.repaid = repaid_dec
        self._payments: List[Dict[str, Any]] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"LRP-0003: invalid decimal {value!r}") from exc

    def repay(self, amount: object, *, on: Optional[dt.date] = None, reference: str = "") -> None:
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("LRP-0004: amount must be positive")
        if amount_dec > self.outstanding:
            raise ValueError("LRP-0005: exceeds outstanding balance")
        self.repaid += amount_dec
        self._payments.append({"id": uuid.uuid4().hex, "amount": str(amount_dec), "on": (on or dt.date.today()).isoformat(), "reference": reference})

    @property
    def outstanding(self) -> Decimal:
        return self.principal - self.repaid

    @property
    def is_closed(self) -> bool:
        return self.outstanding <= 0

    def payments(self) -> List[Dict[str, Any]]:
        return list(self._payments)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "principal": str(self.principal),
            "repaid": str(self.repaid),
            "outstanding": str(self.outstanding),
            "is_closed": self.is_closed,
            "payments": list(self._payments),
        }

    def __len__(self) -> int:
        return len(self._payments)
