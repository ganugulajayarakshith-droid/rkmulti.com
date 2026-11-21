"""M13 Billing — discount_calculator.

Purpose
-------
Line/order discount arithmetic (percent and flat).

Boundary
--------
* Discount arithmetic. Money uses Decimal.

Code → tests/modules/m13_billing/test_discount_calculator.py · 🔒 locked (M13).
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

_TWO = Decimal("0.01")


class DiscountCalculator:
    @staticmethod
    def percent(amount: object, percent: object) -> Decimal:
        amt = Decimal(str(amount))
        pct = Decimal(str(percent))
        if amt < 0 or pct < 0:
            raise ValueError("DISC-0001: amount and percent must be >= 0")
        return (amt * pct / Decimal("100")).quantize(_TWO, rounding=ROUND_HALF_UP)

    @staticmethod
    def flat(amount: object, flat: object) -> Decimal:
        amt = Decimal(str(amount))
        value = Decimal(str(flat))
        if value < 0:
            raise ValueError("DISC-0002: flat discount must be >= 0")
        if value > amt:
            raise ValueError("DISC-0003: discount exceeds amount")
        return value

    def apply(self, amount: object, *, percent: object = None, flat: object = None) -> Decimal:
        after = Decimal(str(amount))
        if flat is not None:
            after -= self.flat(after, flat)
        if percent is not None:
            after -= self.percent(after, percent)
        return after
