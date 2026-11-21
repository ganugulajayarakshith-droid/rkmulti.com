"""M56 Nutrition — nutrition_calculator.

Purpose
-------
Calculates total calories and macros for a list of foods with gram quantities.

Boundary
--------
* Nutrition math only. Data comes from food_database.

Code → tests/modules/m56_nutrition/test_nutrition_calculator.py · 🔒 locked (M56).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

from modules.m56_nutrition.food_database import FoodDatabase


class NutritionCalculator:
    """Computes totals for a food/quantity list."""

    def __init__(self, database: FoodDatabase) -> None:
        if not isinstance(database, FoodDatabase):
            raise TypeError("NCL-0001: expected FoodDatabase")
        self.database = database

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"NCL-0002: invalid decimal {value!r}") from exc

    def calculate(self, items: List[Dict[str, Any]]) -> Dict[str, Any]:
        totals = {"calories": Decimal("0"), "protein_g": Decimal("0"), "carbs_g": Decimal("0"), "fat_g": Decimal("0")}
        for item in items:
            food = self.database.get(item["food_id"])
            grams = self._dec(item["grams"])
            if grams < 0:
                raise ValueError("NCL-0003: grams cannot be negative")
            factor = grams / Decimal("100")
            totals["calories"] += self._dec(food["calories_per_100g"]) * factor
            totals["protein_g"] += self._dec(food["protein_g"]) * factor
            totals["carbs_g"] += self._dec(food["carbs_g"]) * factor
            totals["fat_g"] += self._dec(food["fat_g"]) * factor
        return {key: str(value) for key, value in totals.items()}
