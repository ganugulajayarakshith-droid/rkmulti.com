"""M10 Weighing — billable_quantity.

Purpose
-------
Determines the billable quantity: actual weight when available, otherwise
the ordered quantity.

Boundary
--------
* Pure calculation. Quantity uses Decimal.

Code → tests/modules/m10_weighing/test_billable_quantity.py · 🔒 locked (M10).
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from typing import Optional


def billable_quantity(ordered: object, actual: Optional[object]) -> Decimal:
    """Return actual if provided, else ordered, rounded to 3 decimals."""
    value = Decimal(str(actual)) if actual is not None else Decimal(str(ordered))
    if value < 0:
        raise ValueError("BQ-0001: quantity must be >= 0")
    return value.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def is_variable_quantity(ordered: object, actual: object) -> bool:
    return Decimal(str(ordered)) != Decimal(str(actual))
