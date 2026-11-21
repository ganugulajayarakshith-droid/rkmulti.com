"""M48 Alert — alert_engine.

Purpose
-------
Evaluates alert rules against a context and emits matching alerts ordered by
priority (critical first).

Boundary
--------
* Rule evaluation + ordering only. Delivery lives in M49.

Code → tests/modules/m48_alert/test_alert_engine.py · 🔒 locked (M48).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m48_alert.alert_rule import AlertRule


class AlertEngine:
    """Evaluates alert rules and emits alerts."""

    def __init__(self, rules: Optional[List[AlertRule]] = None) -> None:
        self._rules = list(rules or [])

    def add_rule(self, rule: AlertRule) -> None:
        if not isinstance(rule, AlertRule):
            raise TypeError("ALE-0001: expected AlertRule")
        self._rules.append(rule)

    def evaluate(self, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        matched = [rule for rule in self._rules if rule.matches(context)]
        matched.sort(key=lambda rule: rule.priority.rank, reverse=True)
        return [
            {
                "name": rule.name,
                "field": rule.field,
                "operator": rule.operator,
                "value": str(rule.value),
                "priority": rule.priority.level,
                "channel": rule.channel,
            }
            for rule in matched
        ]

    def rules(self) -> List[AlertRule]:
        return list(self._rules)

    def to_dict(self) -> Dict[str, Any]:
        return {"rules": [rule.to_dict() for rule in self._rules]}

    def __len__(self) -> int:
        return len(self._rules)
