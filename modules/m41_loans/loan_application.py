"""M41 Loans — loan_application.

Purpose
-------
A loan application with lifecycle status transitions.

Boundary
--------
* Application data + status transitions only.

Code → tests/modules/m41_loans/test_loan_application.py · 🔒 locked (M41).
"""

from __future__ import annotations

import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

_STATUSES = {"draft", "submitted", "approved", "rejected", "disbursed"}


class LoanApplication:
    """A loan application."""

    def __init__(
        self,
        applicant_id: str,
        amount: object,
        *,
        purpose: str = "",
        status: str = "draft",
        application_id: Optional[str] = None,
    ) -> None:
        if not applicant_id.strip():
            raise ValueError("LAP-0001: applicant_id cannot be empty")
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("LAP-0002: amount must be positive")
        if status not in _STATUSES:
            raise ValueError(f"LAP-0003: invalid status {status!r}")
        self.application_id = application_id or uuid.uuid4().hex
        self.applicant_id = applicant_id.strip()
        self.amount = amount_dec
        self.purpose = purpose
        self.status = status

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"LAP-0004: invalid decimal {value!r}") from exc

    def submit(self) -> None:
        self.status = "submitted"

    def approve(self) -> None:
        self.status = "approved"

    def reject(self) -> None:
        self.status = "rejected"

    def disburse(self) -> None:
        self.status = "disbursed"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "application_id": self.application_id,
            "applicant_id": self.applicant_id,
            "amount": str(self.amount),
            "purpose": self.purpose,
            "status": self.status,
        }
