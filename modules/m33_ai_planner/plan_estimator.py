"""M33 AI Planner — plan_estimator.

Purpose
-------
Estimates the cost of a draft plan using unit prices per item. Produces a
line-item breakdown plus a total so the customer can confirm with confidence.

Boundary
--------
* Estimation math only. No mutation of the plan.

Code → tests/modules/m33_ai_planner/test_plan_estimator.py · 🔒 locked (M33).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m33_ai_planner.plan_builder import Plan

_ZERO = Decimal("0")


class PlanEstimate:
    """The result of estimating a plan."""

    def __init__(self, plan_id: str, line_items: List[Dict[str, Any]], total: Decimal) -> None:
        self.plan_id = plan_id
        self.line_items = line_items
        self.total = total

    def to_dict(self) -> Dict[str, Any]:
        return {"plan_id": self.plan_id, "line_items": self.line_items, "total": str(self.total)}


class PlanEstimator:
    """Estimates plan cost from a product price map."""

    def __init__(self, prices: Optional[Dict[str, object]] = None) -> None:
        self._prices: Dict[str, Decimal] = {}
        for product, price in (prices or {}).items():
            self.set_price(product, price)

    @staticmethod
    def _to_decimal(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"PE-0001: invalid decimal {value!r}") from exc

    def set_price(self, product: str, price: object) -> None:
        if not product.strip():
            raise ValueError("PE-0002: product cannot be empty")
        amount = self._to_decimal(price)
        if amount < 0:
            raise ValueError("PE-0003: price cannot be negative")
        self._prices[product.strip()] = amount

    def price_of(self, product: str) -> Decimal:
        return self._prices.get(product, _ZERO)

    def estimate(self, plan: Plan) -> PlanEstimate:
        line_items: List[Dict[str, Any]] = []
        total = _ZERO
        for item in plan.items:
            unit_price = self.price_of(item.item)
            amount = (item.quantity * unit_price).quantize(Decimal("0.01"))
            line_items.append(
                {
                    "item": item.item,
                    "business_line": item.business_line,
                    "quantity": str(item.quantity),
                    "unit_price": str(unit_price),
                    "amount": str(amount),
                }
            )
            total += amount
        return PlanEstimate(plan.plan_id, line_items, total)
