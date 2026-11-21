"""M56 Nutrition — food_database.

Purpose
-------
Food database with calories and macros per 100 g.

Boundary
--------
* Reference data only. No nutrition advice.

Code → tests/modules/m56_nutrition/test_food_database.py · 🔒 locked (M56).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List


class FoodDatabase:
    """Food reference data per 100 g."""

    def __init__(self) -> None:
        self._foods: Dict[str, Dict[str, Any]] = {}

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"FDB-0001: invalid decimal {value!r}") from exc

    def add(self, food_id: str, name: str, calories_per_100g: object, protein_g: object, carbs_g: object, fat_g: object) -> None:
        if not food_id.strip():
            raise ValueError("FDB-0002: food_id cannot be empty")
        if not name.strip():
            raise ValueError("FDB-0003: name cannot be empty")
        self._foods[food_id.strip()] = {
            "food_id": food_id.strip(),
            "name": name.strip(),
            "calories_per_100g": self._dec(calories_per_100g),
            "protein_g": self._dec(protein_g),
            "carbs_g": self._dec(carbs_g),
            "fat_g": self._dec(fat_g),
        }

    def get(self, food_id: str) -> Dict[str, Any]:
        if food_id not in self._foods:
            raise KeyError(f"FDB-0004: unknown food {food_id!r}")
        food = self._foods[food_id]
        return {**food, "calories_per_100g": str(food["calories_per_100g"]), "protein_g": str(food["protein_g"]), "carbs_g": str(food["carbs_g"]), "fat_g": str(food["fat_g"])}

    def foods(self) -> List[Dict[str, Any]]:
        return [self.get(food_id) for food_id in self._foods]

    def __len__(self) -> int:
        return len(self._foods)
