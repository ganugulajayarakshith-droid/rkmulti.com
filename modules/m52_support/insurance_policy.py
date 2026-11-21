"""M52 Support — insurance_policy.

Purpose
-------
Insurance policy record with premium, coverage and active window.

Boundary
--------
* Policy record + status only. No claims workflow.

Code → tests/modules/m52_support/test_insurance_policy.py · 🔒 locked (M52).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict


class InsurancePolicy:
    """An insurance policy record."""

    def __init__(
        self,
        policy_type: str,
        premium: object,
        coverage: object,
        start_date: dt.date,
        end_date: dt.date,
    ) -> None:
        if not policy_type.strip():
            raise ValueError("INS-0001: policy_type cannot be empty")
        if end_date <= start_date:
            raise ValueError("INS-0002: end_date must be after start_date")
        premium_dec = self._dec(premium)
        coverage_dec = self._dec(coverage)
        if premium_dec < 0:
            raise ValueError("INS-0003: premium cannot be negative")
        if coverage_dec <= 0:
            raise ValueError("INS-0004: coverage must be positive")
        self.policy_id = uuid.uuid4().hex
        self.policy_type = policy_type.strip()
        self.premium = premium_dec
        self.coverage = coverage_dec
        self.start_date = start_date
        self.end_date = end_date

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"INS-0005: invalid decimal {value!r}") from exc

    def is_active(self, on: dt.date) -> bool:
        return self.start_date <= on <= self.end_date

    def to_dict(self) -> Dict[str, Any]:
        return {
            "policy_id": self.policy_id,
            "policy_type": self.policy_type,
            "premium": str(self.premium),
            "coverage": str(self.coverage),
            "start_date": self.start_date.isoformat(),
            "end_date": self.end_date.isoformat(),
        }
