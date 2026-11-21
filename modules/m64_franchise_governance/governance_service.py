"""M64 Franchise Governance — governance_service.

Purpose
-------
Orchestrates franchise governance: policies, compliance controls, rules, and
role-based access (reusing M03 AccessControl/Role) with an M52 audit trail.

Boundary
--------
* Orchestration only. Data/calculation lives in sibling files.

Code → tests/modules/m64_franchise_governance/test_governance_service.py · 🔒 locked (M64).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m03_identity.access_control import AccessControl
from modules.m03_identity.role import Role
from modules.m43_rules_approval.rule_condition import RuleCondition
from modules.m43_rules_approval.rule_definition import RuleDefinition
from modules.m52_support.audit_log import AuditLog
from modules.m64_franchise_governance.compliance_check import ComplianceCheck
from modules.m64_franchise_governance.compliance_control import ComplianceControl
from modules.m64_franchise_governance.governance_rule import GovernanceRuleEngine
from modules.m64_franchise_governance.policy import Policy
from modules.m64_franchise_governance.policy_library import PolicyLibrary


class GovernanceService:
    def __init__(self, *, access_control: Optional[AccessControl] = None, audit: Optional[AuditLog] = None) -> None:
        self._access = access_control if access_control is not None else AccessControl()
        self._audit = audit if audit is not None else AuditLog()
        self._library = PolicyLibrary(audit=self._audit)
        self._rules = GovernanceRuleEngine()
        self._controls: Dict[str, ComplianceControl] = {}

    def register_role(self, role: Role) -> None:
        self._access.register_role(role)

    def assign_role(self, user_id: str, role_name: str) -> bool:
        return self._access.assign_role(user_id, role_name)

    def can_govern(self, user_id: str, permission: str = "governance:manage") -> bool:
        return self._access.has_permission(user_id, permission)

    def publish_policy(self, policy: Policy) -> Policy:
        return self._library.publish(policy)

    def get_policy(self, policy_id: str) -> Optional[Policy]:
        return self._library.get(policy_id)

    def policies(self) -> List[Policy]:
        return self._library.all()

    def add_rule(
        self,
        name: str,
        conditions: List[RuleCondition],
        *,
        action: str = "allow",
        description: str = "",
    ) -> RuleDefinition:
        return self._rules.add_rule(name, conditions, action=action, description=description)

    def evaluate(self, context: Dict[str, Any]) -> List[Dict[str, Any]]:
        return self._rules.evaluate(context)

    def add_control(self, control: ComplianceControl) -> ComplianceControl:
        if control.control_id in self._controls:
            raise ValueError(f"GOV-0001: control already exists {control.control_id!r}")
        self._controls[control.control_id] = control
        return control

    def run_compliance(self, franchise_id: str, results: Dict[str, bool]) -> ComplianceCheck:
        if not franchise_id.strip():
            raise ValueError("GOV-0002: franchise_id cannot be empty")
        check = ComplianceCheck()
        for control_id, passed in results.items():
            if control_id not in self._controls:
                raise ValueError(f"GOV-0003: unknown control {control_id!r}")
            check.record(control_id, passed)
        self._audit.record("system", "run_compliance", franchise_id, details={"passed": check.passed_count(), "failed": check.failed_count()})
        return check

    def __len__(self) -> int:
        return len(self._library)
