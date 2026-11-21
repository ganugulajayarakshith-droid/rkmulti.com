"""M41 Loans — emi_schedule.

Purpose
-------
Computes EMI, total interest, and an amortization schedule for a loan.

Boundary
--------
* EMI math only. No payment processing.

Code → tests/modules/m41_loans/test_emi_schedule.py · 🔒 locked (M41).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any, Dict, List

_ZERO = Decimal("0")


class EmiSchedule:
    """EMI and amortization for a loan."""

    def __init__(self, principal: object, annual_interest_rate: object, tenure_months: int) -> None:
        principal_dec = self._dec(principal)
        rate_dec = self._dec(annual_interest_rate)
        if principal_dec <= 0:
            raise ValueError("EMI-0001: principal must be positive")
        if rate_dec < 0:
            raise ValueError("EMI-0002: interest rate cannot be negative")
        if tenure_months <= 0:
            raise ValueError("EMI-0003: tenure_months must be positive")
        self.principal = principal_dec
        self.annual_interest_rate = rate_dec
        self.tenure_months = int(tenure_months)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"EMI-0004: invalid decimal {value!r}") from exc

    @property
    def monthly_rate(self) -> Decimal:
        return self.annual_interest_rate / Decimal("12") / Decimal("100")

    def emi_amount(self) -> Decimal:
        rate = self.monthly_rate
        if rate == 0:
            return (self.principal / Decimal(self.tenure_months)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        factor = (Decimal("1") + rate) ** self.tenure_months
        emi = self.principal * rate * factor / (factor - Decimal("1"))
        return emi.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    def total_payable(self) -> Decimal:
        return (self.emi_amount() * Decimal(self.tenure_months)).quantize(Decimal("0.01"))

    def total_interest(self) -> Decimal:
        return (self.total_payable() - self.principal).quantize(Decimal("0.01"))

    def installments(self) -> List[Dict[str, Any]]:
        emi = self.emi_amount()
        rate = self.monthly_rate
        outstanding = self.principal
        result: List[Dict[str, Any]] = []
        for month in range(1, self.tenure_months + 1):
            interest = (outstanding * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            principal_part = emi - interest
            if month == self.tenure_months:
                principal_part = outstanding
            outstanding = max(outstanding - principal_part, _ZERO).quantize(Decimal("0.01"))
            result.append(
                {
                    "month": month,
                    "emi": str(emi),
                    "interest": str(interest),
                    "principal": str(principal_part),
                    "outstanding": str(outstanding),
                }
            )
        return result

    def to_dict(self) -> Dict[str, Any]:
        return {
            "principal": str(self.principal),
            "annual_interest_rate": str(self.annual_interest_rate),
            "tenure_months": self.tenure_months,
            "emi_amount": str(self.emi_amount()),
            "total_interest": str(self.total_interest()),
            "installments": self.installments(),
        }
