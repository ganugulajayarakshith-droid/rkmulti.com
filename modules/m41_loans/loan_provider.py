"""M41 Loans — loan_provider.

Purpose
-------
A lender/loan provider with interest rate, maximum amount, and processing fee.

Boundary
--------
* Provider reference data only.

Code → tests/modules/m41_loans/test_loan_provider.py · 🔒 locked (M41).
"""

from __future__ import annotations

import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional


class LoanProvider:
    """A lender offering loans."""

    def __init__(
        self,
        name: str,
        *,
        interest_rate: object,
        max_amount: object,
        processing_fee: object = "0",
        provider_id: Optional[str] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("LPV-0001: name cannot be empty")
        rate = self._dec(interest_rate)
        maximum = self._dec(max_amount)
        fee = self._dec(processing_fee)
        if rate < 0 or fee < 0:
            raise ValueError("LPV-0002: rate/fee cannot be negative")
        if maximum <= 0:
            raise ValueError("LPV-0003: max_amount must be positive")
        self.provider_id = provider_id or uuid.uuid4().hex
        self.name = name.strip()
        self.interest_rate = rate
        self.max_amount = maximum
        self.processing_fee = fee

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"LPV-0004: invalid decimal {value!r}") from exc

    def to_dict(self) -> Dict[str, Any]:
        return {
            "provider_id": self.provider_id,
            "name": self.name,
            "interest_rate": str(self.interest_rate),
            "max_amount": str(self.max_amount),
            "processing_fee": str(self.processing_fee),
        }
