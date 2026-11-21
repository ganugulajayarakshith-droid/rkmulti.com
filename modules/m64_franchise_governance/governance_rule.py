"""M64 Franchise Governance — governance_rule.

Purpose
-------
Governance rule engine that composes M43 RuleCondition/RuleDefinition and
evaluates them via M43 RuleEngine.

Boundary
--------
* Rule composition + evaluation orchestration.

Code → tests/modules/m64_franchise_governance/test_governance_rule.py · 🔒 locked (M64).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m43_rules_approval.rule_condition import RuleCondition
from modules.m43_rules_approval.rule_definition import RuleDefinition
from modules.m43_rules_approval.rule_engine import RuleEngine


def condition(field: str, operator: str, value: Any) -> RuleCondition:
    return RuleCondition(field, operator, value)


class GovernanceRuleEngine:
    def __init__(self) -> None:
        self._engine = RuleEngine()

    def add_rule(
        self,
        name: str,
        conditions: List[RuleCondition],
        *,
        action: str = "allow",
        description: str = "",
    ) -> RuleDefinition:
        rule = RuleDefinition(name, conditions, action=action, description=description)
        self._engine.add_rule(rule)
        return rule

    def evaluate(self, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        return self._engine.evaluate(context)

    def first_match(self, context: Dict[str, Any]) -> Optional[RuleDefinition]:
        return self._engine.first_match(context)

    def to_dict(self) -> Dict[str, Any]:
        return self._engine.to_dict()

    def __len__(self) -> int:
        return len(self._engine)
