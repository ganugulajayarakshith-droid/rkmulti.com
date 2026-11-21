"""M48 Alert — alert_rule.

Purpose
-------
A rule that matches an alert condition against a context (field/operator/value).

Boundary
--------
* Rule matching only. No dispatch (see alert_engine).

Code → tests/modules/m48_alert/test_alert_rule.py · 🔒 locked (M48).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, Optional

from modules.m48_alert.alert_priority import AlertPriority

_OPERATORS = {"eq", "ne", "gt", "gte", "lt", "lte", "contains"}


class AlertRule:
    """An alert condition rule."""

    def __init__(
        self,
        name: str,
        field: str,
        operator: str,
        value: object,
        *,
        priority: str = "medium",
        channel: str = "push",
    ) -> None:
        if not name.strip():
            raise ValueError("ALR-0001: name cannot be empty")
        if not field.strip():
            raise ValueError("ALR-0002: field cannot be empty")
        if operator not in _OPERATORS:
            raise ValueError(f"ALR-0003: invalid operator {operator!r}")
        self.name = name.strip()
        self.field = field.strip()
        self.operator = operator
        self.value = value
        self.priority = AlertPriority(priority)
        self.channel = channel.strip() or "push"

    def matches(self, context: Dict[str, Any]) -> bool:
        actual = context.get(self.field)
        if actual is None:
            return False
        if self.operator == "eq":
            return str(actual) == str(self.value)
        if self.operator == "ne":
            return str(actual) != str(self.value)
        if self.operator == "contains":
            return str(self.value) in str(actual)
        try:
            left = Decimal(str(actual))
            right = Decimal(str(self.value))
        except InvalidOperation:
            return False
        if self.operator == "gt":
            return left > right
        if self.operator == "gte":
            return left >= right
        if self.operator == "lt":
            return left < right
        if self.operator == "lte":
            return left <= right
        return False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "field": self.field,
            "operator": self.operator,
            "value": str(self.value),
            "priority": self.priority.level,
            "channel": self.channel,
        }
