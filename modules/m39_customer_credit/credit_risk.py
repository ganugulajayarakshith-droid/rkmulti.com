"""M39 Customer Credit — credit_risk.

Purpose
-------
Assesses customer credit risk (low/medium/high) from overdue count, days past
due, and on-time payment rate.

Boundary
--------
* Risk scoring only. No credit decision enforcement.

Code → tests/modules/m39_customer_credit/test_credit_risk.py · 🔒 locked (M39).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict

_BANDS = {"low", "medium", "high"}


class CreditRisk:
    """A credit risk score and band for one customer."""

    def __init__(self, customer_id: str, score: int, band: str, *, reason: str = "") -> None:
        if not customer_id.strip():
            raise ValueError("CRK-0001: customer_id cannot be empty")
        if not 0 <= score <= 100:
            raise ValueError("CRK-0002: score must be between 0 and 100")
        if band not in _BANDS:
            raise ValueError(f"CRK-0003: invalid band {band!r}")
        self.customer_id = customer_id.strip()
        self.score = score
        self.band = band
        self.reason = reason

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "score": self.score,
            "band": self.band,
            "reason": self.reason,
        }


class CreditRiskAssessor:
    """Scores a customer's credit risk."""

    def assess(
        self,
        customer_id: str,
        *,
        overdue_count: int = 0,
        days_past_due: int = 0,
        payment_on_time_rate: object = "1.0",
    ) -> CreditRisk:
        score = 100 - overdue_count * 15 - min(days_past_due, 30)
        rate = Decimal(str(payment_on_time_rate))
        score += int((rate - Decimal("0.5")) * 20)
        score = max(0, min(100, score))
        band = "low" if score >= 70 else "medium" if score >= 40 else "high"
        return CreditRisk(customer_id, score, band, reason="computed")
