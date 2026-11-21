"""M07 Pricing Engine — margin_guard.

Purpose
-------
Ensures a sell price preserves a minimum margin over cost, so below-cost
sales are caught before billing.

Boundary
--------
* Pricing guard only. Money uses Decimal.

Code → tests/modules/m07_pricing/test_margin_guard.py · 🔒 locked (M07).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass
class MarginCheck:
    ok: bool
    margin_percent: Decimal
    message: str


class MarginGuard:
    def __init__(self, min_margin_percent: object = Decimal("0")) -> None:
        self.min_margin_percent = Decimal(str(min_margin_percent))

    def margin_percent(self, cost: object, price: object) -> Decimal:
        c = Decimal(str(cost))
        p = Decimal(str(price))
        if c <= 0:
            raise ValueError("MG-0001: cost must be > 0")
        return ((p - c) / c) * Decimal("100")

    def check(self, cost: object, price: object) -> MarginCheck:
        margin = self.margin_percent(cost, price)
        ok = margin >= self.min_margin_percent
        return MarginCheck(ok=ok, margin_percent=margin, message="ok" if ok else "below_min_margin")

    def is_profitable(self, cost: object, price: object) -> bool:
        return self.check(cost, price).ok

    def enforce(self, cost: object, price: object) -> Decimal:
        value = Decimal(str(price))
        if not self.is_profitable(cost, value):
            raise ValueError("MG-0002: price below minimum margin")
        return value
