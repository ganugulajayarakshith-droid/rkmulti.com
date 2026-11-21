"""M52 Support — fraud_detection.

Purpose
-------
Rule-based fraud scoring for transactions using amount and velocity signals.

Boundary
--------
* Scoring only. No blocking/alerting (see M48).

Code → tests/modules/m52_support/test_fraud_detection.py · 🔒 locked (M52).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict


class FraudDetection:
    """Scores transactions for fraud signals."""

    def __init__(self, amount_threshold: object = "5000", velocity_threshold: int = 5) -> None:
        threshold = self._dec(amount_threshold)
        if threshold <= 0:
            raise ValueError("FRD-0001: amount_threshold must be positive")
        if velocity_threshold < 1:
            raise ValueError("FRD-0002: velocity_threshold must be positive")
        self.amount_threshold = threshold
        self.velocity_threshold = velocity_threshold

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"FRD-0003: invalid decimal {value!r}") from exc

    def assess(self, amount: object, velocity: int) -> Dict[str, Any]:
        amount_dec = self._dec(amount)
        score = 0
        if amount_dec > self.amount_threshold:
            score += 40
        if velocity > self.velocity_threshold:
            score += 40
        if amount_dec > self.amount_threshold * 2:
            score += 20
        score = min(score, 100)
        return {"score": score, "fraudulent": score >= 60}

    def to_dict(self) -> Dict[str, Any]:
        return {"amount_threshold": str(self.amount_threshold), "velocity_threshold": self.velocity_threshold}
