"""M41 Loans — loan_profile.

Purpose
-------
A borrower's loan profile: annual income, existing EMI, and credit score,
used to compute debt-to-income ratio.

Boundary
--------
* Profile data + ratio math only.

Code → tests/modules/m41_loans/test_loan_profile.py · 🔒 locked (M41).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_ZERO = Decimal("0")


class LoanProfile:
    """Borrower financial profile."""

    def __init__(
        self,
        borrower_id: str,
        *,
        annual_income: object = "0",
        existing_emi: object = "0",
        credit_score: Optional[int] = None,
    ) -> None:
        if not borrower_id.strip():
            raise ValueError("LPR-0001: borrower_id cannot be empty")
        income = self._dec(annual_income)
        emi = self._dec(existing_emi)
        if income < 0 or emi < 0:
            raise ValueError("LPR-0002: income/emi cannot be negative")
        self.borrower_id = borrower_id.strip()
        self.annual_income = income
        self.existing_emi = emi
        self.credit_score = credit_score

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"LPR-0003: invalid decimal {value!r}") from exc

    def dti_ratio(self) -> Optional[Decimal]:
        if self.annual_income <= 0:
            return None
        monthly_income = self.annual_income / Decimal("12")
        return (self.existing_emi / monthly_income).quantize(Decimal("0.0001"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "borrower_id": self.borrower_id,
            "annual_income": str(self.annual_income),
            "existing_emi": str(self.existing_emi),
            "credit_score": self.credit_score,
            "dti_ratio": str(self.dti_ratio()) if self.dti_ratio() is not None else None,
        }
