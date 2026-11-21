"""M43 Rules — rule_definition.

Purpose
-------
A named rule composed of conditions that must all pass, with a resulting
action.

Boundary
--------
* Rule composition + evaluation only.

Code → tests/modules/m43_rules_approval/test_rule_definition.py · 🔒 locked (M43).
"""

from __future__ import annotations

from typing import Any, Dict, List

from modules.m43_rules_approval.rule_condition import RuleCondition


class RuleDefinition:
    """A named rule with conditions and an action."""

    def __init__(
        self,
        name: str,
        conditions: List[RuleCondition],
        *,
        action: str = "allow",
        description: str = "",
    ) -> None:
        if not name.strip():
            raise ValueError("RDF-0001: name cannot be empty")
        if not conditions:
            raise ValueError("RDF-0002: conditions cannot be empty")
        self.name = name.strip()
        self.conditions = list(conditions)
        self.action = action
        self.description = description

    def evaluate(self, context: Dict[str, Any]) -> bool:
        return all(condition.evaluate(context) for condition in self.conditions)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "action": self.action,
            "description": self.description,
            "conditions": [c.to_dict() for c in self.conditions],
        }
