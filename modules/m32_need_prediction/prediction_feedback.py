"""M32 Need Prediction — prediction_feedback.

Purpose
-------
Records whether a prediction was accepted, rejected, or what actually
happened, so future predictions improve (cycle length / quantity adjust).

Boundary
--------
* Feedback data + learning adjustment. No order placement.

Code → tests/modules/m32_need_prediction/test_prediction_feedback.py · 🔒 locked (M32).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

_VALID_OUTCOMES = {"accepted", "rejected", "adjusted"}


class PredictionFeedback:
    """One recorded outcome for a past prediction."""

    def __init__(
        self,
        customer_id: str,
        product: str,
        predicted_on: dt.date,
        outcome: str,
        *,
        actual_quantity: Optional[object] = None,
        actual_on: Optional[dt.date] = None,
        note: str = "",
        feedback_id: Optional[str] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("PF-0001: customer_id cannot be empty")
        if not product.strip():
            raise ValueError("PF-0002: product cannot be empty")
        if outcome not in _VALID_OUTCOMES:
            raise ValueError(f"PF-0003: invalid outcome {outcome!r}")
        self.customer_id = customer_id.strip()
        self.product = product.strip()
        self.predicted_on = predicted_on
        self.outcome = outcome
        self.actual_quantity = self._to_decimal(actual_quantity) if actual_quantity is not None else None
        self.actual_on = actual_on
        self.note = note
        self.feedback_id = feedback_id or uuid.uuid4().hex
        self.recorded_at = dt.datetime.now(dt.timezone.utc)

    @staticmethod
    def _to_decimal(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PF-0004: invalid decimal {value!r}") from exc

    def to_dict(self) -> Dict[str, Any]:
        return {
            "feedback_id": self.feedback_id,
            "customer_id": self.customer_id,
            "product": self.product,
            "predicted_on": self.predicted_on.isoformat(),
            "outcome": self.outcome,
            "actual_quantity": str(self.actual_quantity) if self.actual_quantity is not None else None,
            "actual_on": self.actual_on.isoformat() if self.actual_on else None,
            "note": self.note,
            "recorded_at": self.recorded_at.isoformat(),
        }


class PredictionFeedbackStore:
    """Accumulates feedback and learns cycle adjustments from it."""

    def __init__(self) -> None:
        self._items: List[PredictionFeedback] = []

    def add(self, feedback: PredictionFeedback) -> PredictionFeedback:
        if not isinstance(feedback, PredictionFeedback):
            raise TypeError("PF-0005: expected PredictionFeedback")
        self._items.append(feedback)
        return feedback

    def for_customer(self, customer_id: str) -> List[PredictionFeedback]:
        return [f for f in self._items if f.customer_id == customer_id]

    def for_product(self, customer_id: str, product: str) -> List[PredictionFeedback]:
        return [f for f in self._items if f.customer_id == customer_id and f.product == product]

    def acceptance_rate(self, customer_id: str, product: str) -> Decimal:
        items = self.for_product(customer_id, product)
        if not items:
            return Decimal("0")
        accepted = sum(1 for f in items if f.outcome == "accepted")
        return Decimal(accepted) / Decimal(len(items))

    def adjusted_cycle_days(self, base_cycle_days: int, customer_id: str, product: str) -> int:
        if base_cycle_days < 1:
            raise ValueError("PF-0006: base_cycle_days must be positive")
        deltas: List[int] = []
        for feedback in self.for_product(customer_id, product):
            if feedback.actual_on is None:
                continue
            deltas.append((feedback.actual_on - feedback.predicted_on).days)
        if not deltas:
            return base_cycle_days
        adjustment = round(sum(deltas) / len(deltas))
        return max(1, base_cycle_days + adjustment)

    def to_dict(self) -> List[Dict[str, Any]]:
        return [f.to_dict() for f in self._items]

    def __len__(self) -> int:
        return len(self._items)
