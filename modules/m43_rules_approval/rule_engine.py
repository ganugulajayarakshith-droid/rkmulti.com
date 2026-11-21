"""M43 Rules — rule_engine.

Purpose
-------
Evaluates a set of rules against a context and returns the matching rules.

Boundary
--------
* Rule orchestration only.

Code → tests/modules/m43_rules_approval/test_rule_engine.py · 🔒 locked (M43).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m43_rules_approval.rule_definition import RuleDefinition


class RuleEngine:
    """Evaluates rules against a context."""

    def __init__(self, rules: Optional[List[RuleDefinition]] = None) -> None:
        self._rules = list(rules or [])

    def add_rule(self, rule: RuleDefinition) -> None:
        if not isinstance(rule, RuleDefinition):
            raise TypeError("REN-0001: expected RuleDefinition")
        self._rules.append(rule)

    def evaluate(self, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [{"name": r.name, "action": r.action} for r in self._rules if r.evaluate(context)]

    def first_match(self, context: Dict[str, Any]) -> Optional[RuleDefinition]:
        for rule in self._rules:
            if rule.evaluate(context):
                return rule
        return None

    def to_dict(self) -> Dict[str, Any]:
        return {"rules": [r.to_dict() for r in self._rules]}

    def __len__(self) -> int:
        return len(self._rules)
