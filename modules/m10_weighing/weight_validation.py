"""M10 Weighing — weight_validation.

Purpose
-------
Validates an actual weight against ordered weight with a tolerance, to
catch wrong/over/under weighs before billing.

Boundary
--------
* Validation only. Weight uses Decimal.

Code → tests/modules/m10_weighing/test_weight_validation.py · 🔒 locked (M10).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass
class WeightCheck:
    ok: bool
    deviation_percent: Decimal
    message: str


class WeightValidation:
    def __init__(self, tolerance_percent: object = Decimal("5")) -> None:
        self.tolerance_percent = Decimal(str(tolerance_percent))

    def deviation_percent(self, ordered: object, actual: object) -> Decimal:
        o = Decimal(str(ordered))
        a = Decimal(str(actual))
        if o == 0:
            return Decimal("0")
        return (abs(a - o) / o) * Decimal("100")

    def check(self, ordered: object, actual: object) -> WeightCheck:
        deviation = self.deviation_percent(ordered, actual)
        ok = deviation <= self.tolerance_percent
        return WeightCheck(ok=ok, deviation_percent=deviation, message="ok" if ok else "outside_tolerance")

    def is_valid(self, ordered: object, actual: object) -> bool:
        return self.check(ordered, actual).ok
