"""M07 Pricing Engine — product_price_calc.

Purpose
-------
Pure line-amount arithmetic: quantity × rate, rounded to paise.

Boundary
--------
* Calculation only. Money uses Decimal; no float.

Code → tests/modules/m07_pricing/test_product_price_calc.py · 🔒 locked (M07).
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

_AMOUNT_DIGITS = Decimal("0.01")


def calculate_amount(quantity: object, rate: object) -> Decimal:
    """Return ``quantity * rate`` rounded to 2 decimal places."""
    qty = Decimal(str(quantity))
    price = Decimal(str(rate))
    if qty < 0 or price < 0:
        raise ValueError("PPC-0001: quantity and rate must be >= 0")
    return (qty * price).quantize(_AMOUNT_DIGITS, rounding=ROUND_HALF_UP)


def calculate_discount(amount: object, percent: object) -> Decimal:
    """Return the discount amount for ``percent`` off ``amount``."""
    amt = Decimal(str(amount))
    pct = Decimal(str(percent))
    if amt < 0 or pct < 0:
        raise ValueError("PPC-0002: amount and percent must be >= 0")
    return (amt * pct / Decimal("100")).quantize(_AMOUNT_DIGITS, rounding=ROUND_HALF_UP)


def apply_discount(amount: object, percent: object) -> Decimal:
    """Return ``amount`` minus a ``percent`` discount."""
    amt = Decimal(str(amount))
    return amt - calculate_discount(amt, percent)
