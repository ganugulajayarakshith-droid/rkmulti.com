"""M33 AI Planner — plan_template.

Purpose
-------
A reusable, date-agnostic plan template (regular groceries, water, laundry
arrangement). Templates are instantiated by plan_builder into a concrete plan.

Boundary
--------
* Template data only. No estimation, editing, or execution.

Code → tests/modules/m33_ai_planner/test_plan_template.py · 🔒 locked (M33).
"""

from __future__ import annotations

import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine


class PlanTemplate:
    """A named, reusable list of plan items."""

    def __init__(
        self,
        name: str,
        *,
        items: Optional[List[Dict[str, Any]]] = None,
        template_id: Optional[str] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("PT-0001: name cannot be empty")
        self.name = name.strip()
        self.template_id = template_id or uuid.uuid4().hex
        self._items: List[Dict[str, Any]] = []
        for item in items or []:
            self.add_item(item)

    def add_item(self, item: Dict[str, Any]) -> None:
        if not isinstance(item, dict):
            raise TypeError("PT-0002: item must be a dict")
        name = str(item.get("item", "")).strip()
        if not name:
            raise ValueError("PT-0003: item name cannot be empty")
        try:
            quantity = Decimal(str(item.get("quantity", "")))
        except InvalidOperation as exc:
            raise ValueError(f"PT-0004: invalid quantity {item.get('quantity')!r}") from exc
        if quantity <= 0:
            raise ValueError("PT-0005: quantity must be positive")
        try:
            offset_days = int(item.get("offset_days", 0) or 0)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"PT-0006: invalid offset_days {item.get('offset_days')!r}") from exc
        self._items.append(
            {
                "item": name,
                "business_line": BusinessLine.parse(item.get("business_line", "veg")).value,
                "quantity": quantity,
                "unit": str(item.get("unit", "unit")).strip() or "unit",
                "offset_days": offset_days,
            }
        )

    def remove_item(self, index: int) -> Dict[str, Any]:
        return self._items.pop(index)

    def items(self) -> List[Dict[str, Any]]:
        return [dict(item) for item in self._items]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "template_id": self.template_id,
            "name": self.name,
            "items": [
                {**item, "quantity": str(item["quantity"])} for item in self._items
            ],
        }

    def __len__(self) -> int:
        return len(self._items)
