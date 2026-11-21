"""M32 Need Prediction — reorder_prediction.

Purpose
-------
Predicts when a customer will need to reorder a product and how much, from
their purchase pattern + consumption cycle (+ optional seasonal factor).

Boundary
--------
* Prediction math only. Suggestion-first; never auto-orders.

Code → tests/modules/m32_need_prediction/test_reorder_prediction.py · 🔒 locked (M32).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine
from modules.m31_commerce_brain.consumption_cycle import ConsumptionCycleCatalog
from modules.m31_commerce_brain.purchase_pattern import PurchasePattern
from modules.m32_need_prediction.seasonal_factor import SeasonalFactorCatalog

_ZERO = Decimal("0")


class ReorderPrediction:
    """A single predicted reorder for a customer + product."""

    def __init__(
        self,
        customer_id: str,
        product: str,
        predicted_on: dt.date,
        suggested_quantity: Decimal,
        *,
        business_line: str = "kirana",
        unit: str = "unit",
        confidence: object = "0.5",
        basis: str = "",
    ) -> None:
        if not customer_id.strip():
            raise ValueError("RP-0001: customer_id cannot be empty")
        if not product.strip():
            raise ValueError("RP-0002: product cannot be empty")
        try:
            qty = Decimal(str(suggested_quantity))
            conf = Decimal(str(confidence))
        except InvalidOperation as exc:
            raise ValueError(
                f"RP-0003: invalid numeric value {suggested_quantity!r}/{confidence!r}"
            ) from exc
        if qty < 0:
            raise ValueError("RP-0004: suggested_quantity cannot be negative")
        if not 0 <= conf <= 1:
            raise ValueError("RP-0005: confidence must be between 0 and 1")
        self.customer_id = customer_id.strip()
        self.product = product.strip()
        self.predicted_on = predicted_on
        self.suggested_quantity = qty
        self.business_line = BusinessLine.parse(business_line).value
        self.unit = unit
        self.confidence = conf
        self.basis = basis

    def is_due(self, on: Optional[dt.date] = None) -> bool:
        return (on or dt.date.today()) >= self.predicted_on

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "product": self.product,
            "business_line": self.business_line,
            "unit": self.unit,
            "predicted_on": self.predicted_on.isoformat(),
            "suggested_quantity": str(self.suggested_quantity),
            "confidence": str(self.confidence),
            "basis": self.basis,
        }


class ReorderPredictor:
    """Turns purchase patterns + cycles into reorder predictions."""

    def __init__(
        self,
        cycles: Optional[ConsumptionCycleCatalog] = None,
        seasonal: Optional[SeasonalFactorCatalog] = None,
    ) -> None:
        self.cycles = cycles or ConsumptionCycleCatalog()
        self.seasonal = seasonal or SeasonalFactorCatalog()

    def predict(self, pattern: PurchasePattern, *, on: Optional[dt.date] = None) -> Optional[ReorderPrediction]:
        if pattern.purchase_count == 0:
            return None
        cycle = self.cycles.get(pattern.product)
        if cycle is None:
            return None
        today = on or dt.date.today()
        base_qty = pattern.average_quantity if pattern.average_quantity > 0 else cycle.typical_quantity
        seasonal_qty = self.seasonal.apply(pattern.product, today.month, base_qty)
        predicted_on = pattern.next_expected_on(cycle.cycle_days)
        return ReorderPrediction(
            pattern.customer_id,
            pattern.product,
            predicted_on,
            seasonal_qty,
            business_line=pattern.business_line,
            unit=pattern.unit,
            confidence=self._confidence(pattern),
            basis=f"cycle={cycle.cycle_days}d pattern={pattern.days_between}d",
        )

    def predict_all(self, patterns: List[PurchasePattern], *, on: Optional[dt.date] = None) -> List[ReorderPrediction]:
        result: List[ReorderPrediction] = []
        for pattern in patterns:
            prediction = self.predict(pattern, on=on)
            if prediction is not None:
                result.append(prediction)
        return result

    @staticmethod
    def _confidence(pattern: PurchasePattern) -> Decimal:
        if pattern.purchase_count >= 5:
            return Decimal("0.85")
        if pattern.purchase_count >= 3:
            return Decimal("0.70")
        return Decimal("0.50")
