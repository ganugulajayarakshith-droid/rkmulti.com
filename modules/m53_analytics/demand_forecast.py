"""M53 Analytics — demand_forecast.

Purpose
-------
Forecasts next-period demand using a simple moving average over recent history.

Boundary
--------
* Forecast math only. No ordering (see M12).

Code → tests/modules/m53_analytics/test_demand_forecast.py · 🔒 locked (M53).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class DemandForecast:
    """Simple moving-average demand forecaster."""

    def __init__(self, window: int = 3) -> None:
        if window < 1:
            raise ValueError("DFC-0001: window must be positive")
        self.window = window
        self._history: List[Decimal] = []

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"DFC-0002: invalid decimal {value!r}") from exc

    def record(self, demand: object) -> None:
        demand_dec = self._dec(demand)
        if demand_dec < 0:
            raise ValueError("DFC-0003: demand cannot be negative")
        self._history.append(demand_dec)

    def forecast(self) -> Decimal:
        if not self._history:
            return Decimal("0")
        recent = self._history[-self.window :]
        return sum(recent, Decimal("0")) / len(recent)

    def history(self) -> List[Decimal]:
        return list(self._history)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "window": self.window,
            "forecast": str(self.forecast()),
            "history": [str(v) for v in self._history],
        }

    def __len__(self) -> int:
        return len(self._history)
