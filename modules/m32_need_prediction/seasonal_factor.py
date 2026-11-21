"""M32 Need Prediction — seasonal_factor.

Purpose
-------
Seasonal demand multipliers per product / business line and calendar month.
Used to raise or lower predicted quantities (summer water up, festival veg
up, monsoon laundry down, etc.).

Boundary
--------
* Multiplier reference + lookup only. Demand math lives in reorder_prediction.

Code → tests/modules/m32_need_prediction/test_seasonal_factor.py · 🔒 locked (M32).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional, Tuple

_ONE = Decimal("1")


class SeasonalFactor:
    """A per-product, per-month demand multiplier."""

    def __init__(self, product: str, month: int, factor: object, *, reason: str = "") -> None:
        if not product.strip():
            raise ValueError("SF-0001: product cannot be empty")
        if not 1 <= month <= 12:
            raise ValueError("SF-0002: month must be 1..12")
        try:
            factor_dec = Decimal(str(factor))
        except InvalidOperation as exc:
            raise ValueError(f"SF-0003: invalid factor {factor!r}") from exc
        if factor_dec < 0:
            raise ValueError("SF-0004: factor cannot be negative")
        self.product = product.strip()
        self.month = month
        self.factor = factor_dec
        self.reason = reason

    def apply(self, quantity: object) -> Decimal:
        try:
            qty = Decimal(str(quantity))
        except InvalidOperation as exc:
            raise ValueError(f"SF-0005: invalid quantity {quantity!r}") from exc
        return (qty * self.factor).quantize(Decimal("0.01"))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product": self.product,
            "month": self.month,
            "factor": str(self.factor),
            "reason": self.reason,
        }


class SeasonalFactorCatalog:
    """Lookup of seasonal factors keyed by product + month."""

    def __init__(self) -> None:
        self._factors: Dict[Tuple[str, int], SeasonalFactor] = {}

    def set(self, factor: SeasonalFactor) -> SeasonalFactor:
        self._factors[(factor.product, factor.month)] = factor
        return factor

    def get(self, product: str, month: int) -> Optional[SeasonalFactor]:
        return self._factors.get((product, month))

    def factor_for(self, product: str, month: int) -> Decimal:
        factor = self.get(product, month)
        return factor.factor if factor else _ONE

    def apply(self, product: str, month: int, quantity: object) -> Decimal:
        try:
            qty = Decimal(str(quantity))
        except InvalidOperation as exc:
            raise ValueError(f"SF-0005: invalid quantity {quantity!r}") from exc
        return (qty * self.factor_for(product, month)).quantize(Decimal("0.01"))

    def month_of(self, on: dt.date) -> int:
        return on.month

    def to_dict(self) -> Dict[str, Any]:
        return {f"{p}:{m}": f.to_dict() for (p, m), f in self._factors.items()}

    def __len__(self) -> int:
        return len(self._factors)
