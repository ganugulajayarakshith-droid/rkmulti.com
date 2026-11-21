"""M56 Nutrition — grocery_link.

Purpose
-------
Maps meal-plan food items to grocery SKUs to produce a cart-ready list.

Boundary
--------
* Mapping + list generation only. Cart execution lives in M11.

Code → tests/modules/m56_nutrition/test_grocery_link.py · 🔒 locked (M56).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional


class GroceryLink:
    """Maps foods to grocery SKUs and builds a grocery list."""

    def __init__(self) -> None:
        self._mapping: Dict[str, str] = {}

    def link(self, food_id: str, sku: str) -> None:
        if not food_id.strip():
            raise ValueError("GRL-0001: food_id cannot be empty")
        if not sku.strip():
            raise ValueError("GRL-0002: sku cannot be empty")
        self._mapping[food_id.strip()] = sku.strip()

    def resolve(self, food_id: str) -> Optional[str]:
        return self._mapping.get(food_id)

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"GRL-0003: invalid decimal {value!r}") from exc

    def to_grocery_list(self, meal_plan: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        items: List[Dict[str, str]] = []
        for entry in meal_plan:
            sku = self.resolve(entry["food_id"])
            if sku is None:
                raise KeyError(f"GRL-0004: no SKU mapped for {entry['food_id']!r}")
            grams = self._dec(entry["grams"])
            if grams < 0:
                raise ValueError("GRL-0005: grams cannot be negative")
            items.append({"sku": sku, "grams": str(grams)})
        return items

    def to_dict(self) -> Dict[str, Any]:
        return {"mapping": dict(self._mapping)}

    def __len__(self) -> int:
        return len(self._mapping)
