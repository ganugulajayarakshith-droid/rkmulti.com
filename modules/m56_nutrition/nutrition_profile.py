"""M56 Nutrition — nutrition_profile.

Purpose
-------
Personal nutrition profile with BMR (Mifflin-St Jeor) and daily calorie needs.

Boundary
--------
* General guidance only — not medical advice. Health data requires consent (M52).

Code → tests/modules/m56_nutrition/test_nutrition_profile.py · 🔒 locked (M56).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict

_ACTIVITY_FACTORS = {
    "sedentary": Decimal("1.2"),
    "light": Decimal("1.375"),
    "moderate": Decimal("1.55"),
    "active": Decimal("1.725"),
    "very_active": Decimal("1.9"),
}
_SEXES = {"male", "female"}


class NutritionProfile:
    """Personal nutrition profile."""

    def __init__(
        self,
        name: str,
        age: object,
        weight_kg: object,
        height_cm: object,
        *,
        sex: str = "male",
        activity: str = "moderate",
    ) -> None:
        if not name.strip():
            raise ValueError("NPR-0001: name cannot be empty")
        if sex not in _SEXES:
            raise ValueError(f"NPR-0002: invalid sex {sex!r}")
        if activity not in _ACTIVITY_FACTORS:
            raise ValueError(f"NPR-0003: invalid activity {activity!r}")
        self.name = name.strip()
        self.age = self._dec(age)
        self.weight_kg = self._dec(weight_kg)
        self.height_cm = self._dec(height_cm)
        self.sex = sex
        self.activity = activity

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"NPR-0004: invalid decimal {value!r}") from exc

    def bmr(self) -> Decimal:
        base = Decimal("10") * self.weight_kg + Decimal("6.25") * self.height_cm - Decimal("5") * self.age
        base += Decimal("5") if self.sex == "male" else Decimal("-161")
        return base

    def tdee(self) -> Decimal:
        return self.bmr() * _ACTIVITY_FACTORS[self.activity]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "age": str(self.age),
            "weight_kg": str(self.weight_kg),
            "height_cm": str(self.height_cm),
            "sex": self.sex,
            "activity": self.activity,
            "bmr": str(self.bmr()),
            "tdee": str(self.tdee()),
        }
