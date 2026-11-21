"""M32 Need Prediction — need_predictor.

Purpose
-------
Orchestrates the other M32 pieces into a single customer-facing answer:
"here is what you likely need, when, and why" — suggestion-first, never
auto-spending.

Boundary
--------
* Orchestration + ranking only. Each underlying estimate lives in its own file.

Code → tests/modules/m32_need_prediction/test_need_predictor.py · 🔒 locked (M32).
"""

from __future__ import annotations

import datetime as dt
from typing import Any, Dict, List, Optional

from modules.m31_commerce_brain.consumption_cycle import ConsumptionCycleCatalog
from modules.m31_commerce_brain.purchase_pattern import PurchasePattern
from modules.m32_need_prediction.reorder_prediction import ReorderPrediction, ReorderPredictor
from modules.m32_need_prediction.seasonal_factor import SeasonalFactorCatalog

_URGENCY_ORDER = {"due": 0, "soon": 1, "planned": 2}


class NeedPrediction:
    """A reorder prediction annotated with urgency and a human reason."""

    def __init__(self, reorder: ReorderPrediction, *, urgency: str = "normal", reason: str = "") -> None:
        self.reorder = reorder
        self.urgency = urgency
        self.reason = reason

    def to_dict(self) -> Dict[str, Any]:
        return {**self.reorder.to_dict(), "urgency": self.urgency, "reason": self.reason}


class NeedPredictor:
    """Produces and ranks customer need predictions."""

    def __init__(
        self,
        cycles: Optional[ConsumptionCycleCatalog] = None,
        seasonal: Optional[SeasonalFactorCatalog] = None,
    ) -> None:
        self.reorder_predictor = ReorderPredictor(cycles=cycles, seasonal=seasonal)

    def predict(self, patterns: List[PurchasePattern], *, on: Optional[dt.date] = None) -> List[NeedPrediction]:
        reorder_predictions = self.reorder_predictor.predict_all(patterns, on=on)
        today = on or dt.date.today()
        needs: List[NeedPrediction] = []
        for prediction in reorder_predictions:
            days = (prediction.predicted_on - today).days
            if days <= 0:
                urgency = "due"
                reason = f"expected reorder by {prediction.predicted_on.isoformat()}"
            elif days <= 2:
                urgency = "soon"
                reason = f"running out in {days} day(s)"
            else:
                urgency = "planned"
                reason = f"upcoming need in {days} day(s)"
            needs.append(NeedPrediction(prediction, urgency=urgency, reason=reason))
        needs.sort(key=lambda need: _URGENCY_ORDER[need.urgency])
        return needs

    def due(self, needs: List[NeedPrediction]) -> List[NeedPrediction]:
        return [n for n in needs if n.urgency == "due"]

    def soon(self, needs: List[NeedPrediction]) -> List[NeedPrediction]:
        return [n for n in needs if n.urgency == "soon"]
