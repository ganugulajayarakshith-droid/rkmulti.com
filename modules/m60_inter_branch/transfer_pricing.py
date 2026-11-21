"""M60 Inter-Branch Inventory — transfer_pricing.

Purpose
-------
Valuation of inter-branch transfers: unit cost, optional markup, and line
values. Reuses M07 line-amount arithmetic.

Boundary
--------
* Calculation only. Money uses Decimal.

Code → tests/modules/m60_inter_branch/test_transfer_pricing.py · 🔒 locked (M60).
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

from modules.m07_pricing.product_price_calc import calculate_amount

_PAISE = Decimal("0.01")


class TransferPricing:
    def __init__(self, *, markup_percent: object = "0") -> None:
        markup = Decimal(str(markup_percent))
        if markup < 0:
            raise ValueError("TRP-0001: markup_percent cannot be negative")
        self.markup_percent = markup

    def transfer_price(self, unit_cost: object, markup_percent: object = None) -> Decimal:
        cost = Decimal(str(unit_cost))
        if cost < 0:
            raise ValueError("TRP-0002: unit_cost cannot be negative")
        percent = self.markup_percent if markup_percent is None else Decimal(str(markup_percent))
        if percent < 0:
            raise ValueError("TRP-0001: markup_percent cannot be negative")
        return (cost * (Decimal("1") + percent / Decimal("100"))).quantize(_PAISE, rounding=ROUND_HALF_UP)

    def line_value(self, quantity: object, unit_cost: object) -> Decimal:
        return calculate_amount(quantity, unit_cost)

    def transfer_value(self, quantity: object, unit_cost: object, markup_percent: object = None) -> Decimal:
        return calculate_amount(quantity, self.transfer_price(unit_cost, markup_percent))
