"""M33 AI Planner — plan_builder.

Purpose
-------
Builds a draft plan from raw items or from a plan_template. The plan is the
core object later estimated, edited, confirmed, and executed.

Boundary
--------
* Plan construction + item coercion only.

Code → tests/modules/m33_ai_planner/test_plan_builder.py · 🔒 locked (M33).
"""

from __future__ import annotations

import datetime as dt
import uuid
from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional, Union

from modules.m02_business.business_line import BusinessLine
from modules.m33_ai_planner.plan_template import PlanTemplate

_VALID_STATUSES = {"draft", "confirmed", "executing", "completed", "cancelled"}


class PlanItem:
    """One line item inside a plan."""

    def __init__(
        self,
        item: str,
        business_line: str,
        quantity: object,
        unit: str,
        scheduled_on: dt.date,
        estimated_amount: object = "0",
        notes: str = "",
    ) -> None:
        if not item.strip():
            raise ValueError("PB-0001: item cannot be empty")
        try:
            qty = Decimal(str(quantity))
        except InvalidOperation as exc:
            raise ValueError(f"PB-0002: invalid quantity {quantity!r}") from exc
        if qty <= 0:
            raise ValueError("PB-0003: quantity must be positive")
        try:
            amount = Decimal(str(estimated_amount))
        except InvalidOperation as exc:
            raise ValueError(f"PB-0004: invalid estimated_amount {estimated_amount!r}") from exc
        if amount < 0:
            raise ValueError("PB-0005: estimated_amount cannot be negative")
        self.item = item.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.quantity = qty
        self.unit = unit.strip() or "unit"
        self.scheduled_on = scheduled_on
        self.estimated_amount = amount
        self.notes = notes

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item": self.item,
            "business_line": self.business_line,
            "quantity": str(self.quantity),
            "unit": self.unit,
            "scheduled_on": self.scheduled_on.isoformat(),
            "estimated_amount": str(self.estimated_amount),
            "notes": self.notes,
        }


class Plan:
    """A concrete, dated plan for one customer."""

    def __init__(
        self,
        customer_id: str,
        name: str,
        items: Optional[List[PlanItem]] = None,
        *,
        status: str = "draft",
        plan_id: Optional[str] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("PB-0006: customer_id cannot be empty")
        if not name.strip():
            raise ValueError("PB-0007: name cannot be empty")
        if status not in _VALID_STATUSES:
            raise ValueError(f"PB-0008: invalid status {status!r}")
        self.plan_id = plan_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.name = name.strip()
        self.items = list(items or [])
        self.status = status
        self.created_at = dt.datetime.now(dt.timezone.utc)
        self.confirmed_at: Optional[dt.datetime] = None

    def add_item(self, item: PlanItem) -> None:
        if not isinstance(item, PlanItem):
            raise TypeError("PB-0009: expected PlanItem")
        self.items.append(item)

    def remove_item(self, index: int) -> PlanItem:
        return self.items.pop(index)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "plan_id": self.plan_id,
            "customer_id": self.customer_id,
            "name": self.name,
            "status": self.status,
            "items": [item.to_dict() for item in self.items],
            "created_at": self.created_at.isoformat(),
            "confirmed_at": self.confirmed_at.isoformat() if self.confirmed_at else None,
        }

    def __len__(self) -> int:
        return len(self.items)


class PlanBuilder:
    """Builds plans from raw items or from a template."""

    def build(
        self,
        customer_id: str,
        name: str,
        items: List[Union[PlanItem, Dict[str, Any]]],
        *,
        plan_id: Optional[str] = None,
    ) -> Plan:
        plan = Plan(customer_id, name, plan_id=plan_id)
        for item in items:
            plan.add_item(item if isinstance(item, PlanItem) else self._from_dict(item))
        return plan

    def build_from_template(
        self,
        customer_id: str,
        name: str,
        template: PlanTemplate,
        *,
        on: Optional[dt.date] = None,
    ) -> Plan:
        start = on or dt.date.today()
        items: List[PlanItem] = []
        for item in template.items():
            items.append(
                PlanItem(
                    item["item"],
                    item["business_line"],
                    item["quantity"],
                    item["unit"],
                    start + dt.timedelta(days=item["offset_days"]),
                )
            )
        return Plan(customer_id, name, items=items)

    @staticmethod
    def _from_dict(item: Dict[str, Any]) -> PlanItem:
        if not isinstance(item, dict):
            raise TypeError("PB-0010: item must be a dict or PlanItem")
        return PlanItem(
            item["item"],
            item.get("business_line", "veg"),
            item.get("quantity", 1),
            item.get("unit", "unit"),
            item.get("scheduled_on", dt.date.today()),
            item.get("estimated_amount", "0"),
            item.get("notes", ""),
        )
