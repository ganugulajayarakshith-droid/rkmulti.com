"""M56 Nutrition — meal_planner.

Purpose
-------
Builds a simple meal plan that distributes a target calorie budget evenly
across chosen foods, returning per-food gram portions.

Boundary
--------
* General guidance only — not medical advice.

Code → tests/modules/m56_nutrition/test_meal_planner.py · 🔒 locked (M56).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

from modules.m56_nutrition.food_database import FoodDatabase


class MealPlanner:
    """Distributes calories across foods into a meal plan."""

    def __init__(self, database: FoodDatabase) -> None:
        if not isinstance(database, FoodDatabase):
            raise TypeError("MPL-0001: expected FoodDatabase")
        self.database = database

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"MPL-0002: invalid decimal {value!r}") from exc

    def plan(self, target_calories: object, food_ids: List[str]) -> Dict[str, Any]:
        target = self._dec(target_calories)
        if target <= 0:
            raise ValueError("MPL-0003: target_calories must be positive")
        if not food_ids:
            raise ValueError("MPL-0004: food_ids cannot be empty")
        per_food_calories = target / len(food_ids)
        items: List[Dict[str, str]] = []
        for food_id in food_ids:
            food = self.database.get(food_id)
            cal_per_100g = self._dec(food["calories_per_100g"])
            if cal_per_100g <= 0:
                raise ValueError(f"MPL-0005: food {food_id!r} has no calories")
            grams = (per_food_calories / cal_per_100g) * Decimal("100")
            items.append({"food_id": food_id, "grams": str(grams), "calories": str(per_food_calories)})
        return {"target_calories": str(target), "items": items}

    def __len__(self) -> int:
        return 0
