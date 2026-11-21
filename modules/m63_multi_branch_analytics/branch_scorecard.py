"""M63 Multi-Branch Analytics — branch_scorecard.

Purpose
-------
Weighted scorecard that turns a branch's metrics into a single composite score.

Boundary
--------
* Weighted scoring. Numbers use Decimal.

Code → tests/modules/m63_multi_branch_analytics/test_branch_scorecard.py · 🔒 locked (M63).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

_PAISE = Decimal("0.01")


class BranchScorecard:
    def __init__(self, *, weights: Optional[Dict[str, object]] = None) -> None:
        self._weights: Dict[str, Decimal] = {}
        for name, weight in (weights or {}).items():
            self.set_weight(name, weight)

    def set_weight(self, name: str, weight: object) -> Decimal:
        if not name.strip():
            raise ValueError("BSC-0001: weight name cannot be empty")
        value = Decimal(str(weight))
        if value < 0:
            raise ValueError("BSC-0002: weight cannot be negative")
        self._weights[name.strip()] = value
        return value

    def score(self, metrics: Dict[str, object]) -> Decimal:
        total = Decimal("0")
        for name, weight in self._weights.items():
            value = Decimal(str(metrics.get(name, "0")))
            total += value * weight
        return total.quantize(_PAISE)

    def weights(self) -> Dict[str, Decimal]:
        return dict(self._weights)

    def to_dict(self) -> Dict[str, Any]:
        return {"weights": {name: str(weight) for name, weight in self._weights.items()}}
