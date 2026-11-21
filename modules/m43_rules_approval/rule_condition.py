"""M43 Rules — rule_condition.

Purpose
-------
A single condition (field, operator, value) evaluated against a context dict.

Boundary
--------
* Condition evaluation only.

Code → tests/modules/m43_rules_approval/test_rule_condition.py · 🔒 locked (M43).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict

_OPERATORS = {"eq", "ne", "gt", "gte", "lt", "lte", "in", "contains"}


class RuleCondition:
    """One field-level condition."""

    def __init__(self, field: str, operator: str, value: Any) -> None:
        if not field.strip():
            raise ValueError("RCN-0001: field cannot be empty")
        if operator not in _OPERATORS:
            raise ValueError(f"RCN-0002: invalid operator {operator!r}")
        self.field = field.strip()
        self.operator = operator
        self.value = value

    def evaluate(self, context: Dict[str, Any]) -> bool:
        actual = context.get(self.field)
        if self.operator == "eq":
            return actual == self.value
        if self.operator == "ne":
            return actual != self.value
        if self.operator == "in":
            try:
                return actual in self.value
            except TypeError:
                return False
        if self.operator == "contains":
            try:
                return self.value in actual
            except TypeError:
                return False
        try:
            a = Decimal(str(actual))
            v = Decimal(str(self.value))
        except (InvalidOperation, TypeError, ValueError):
            return False
        if self.operator == "gt":
            return a > v
        if self.operator == "gte":
            return a >= v
        if self.operator == "lt":
            return a < v
        if self.operator == "lte":
            return a <= v
        return False

    def to_dict(self) -> Dict[str, Any]:
        return {"field": self.field, "operator": self.operator, "value": self.value}
