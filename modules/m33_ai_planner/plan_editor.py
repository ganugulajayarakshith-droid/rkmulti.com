"""M33 AI Planner — plan_editor.

Purpose
-------
Edits a plan while it is still a draft, then confirms or cancels it. Once
confirmed the plan becomes immutable (execution happens in plan_executor).

Boundary
--------
* Draft-only mutation + confirm/cancel transitions.

Code → tests/modules/m33_ai_planner/test_plan_editor.py · 🔒 locked (M33).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal, InvalidOperation
from typing import Optional

from modules.m33_ai_planner.plan_builder import Plan, PlanItem


class PlanEditor:
    """Draft plan editing + confirmation."""

    @staticmethod
    def _require_draft(plan: Plan) -> None:
        if plan.status != "draft":
            raise ValueError(f"PD-0001: plan {plan.status!r} is not editable")

    def add_item(self, plan: Plan, item: PlanItem) -> None:
        self._require_draft(plan)
        plan.add_item(item)

    def remove_item(self, plan: Plan, index: int) -> PlanItem:
        self._require_draft(plan)
        return plan.remove_item(index)

    def update_quantity(self, plan: Plan, index: int, quantity: object) -> None:
        self._require_draft(plan)
        try:
            qty = Decimal(str(quantity))
        except InvalidOperation as exc:
            raise ValueError(f"PD-0002: invalid quantity {quantity!r}") from exc
        if qty <= 0:
            raise ValueError("PD-0003: quantity must be positive")
        plan.items[index].quantity = qty

    def reschedule(self, plan: Plan, index: int, scheduled_on: dt.date) -> None:
        self._require_draft(plan)
        plan.items[index].scheduled_on = scheduled_on

    def confirm(self, plan: Plan) -> None:
        self._require_draft(plan)
        plan.status = "confirmed"
        plan.confirmed_at = dt.datetime.now(dt.timezone.utc)

    def cancel(self, plan: Plan) -> None:
        self._require_draft(plan)
        plan.status = "cancelled"
