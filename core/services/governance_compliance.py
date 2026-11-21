"""M64 Franchise Governance & Compliance — persistence-aware service.

Persists policies, compliance controls, compliance results (scorecards), and an
audit trail. Policy/control validation and rule evaluation are delegated to
``modules.m64_franchise_governance``.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session

from core.repositories import GovernanceRepository
from core.services.exceptions import ConflictError, NotFoundError
from modules.m64_franchise_governance.compliance_check import ComplianceCheck
from modules.m64_franchise_governance.compliance_control import ComplianceControl
from modules.m64_franchise_governance.governance_rule import GovernanceRuleEngine, condition
from modules.m64_franchise_governance.policy import Policy


class GovernanceComplianceService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.repo = GovernanceRepository(session)

    # -- policies -----------------------------------------------------------
    def publish_policy(
        self,
        policy_id: str,
        title: str,
        *,
        category: str = "operations",
        version: str = "1.0",
        content: str = "",
        mandatory: bool = False,
        owner: Optional[str] = None,
    ) -> Dict[str, Any]:
        policy = Policy(policy_id, title, category=category, version=version, content=content, mandatory=mandatory, owner=owner)
        if self.repo.get_policy(policy.policy_id) is not None:
            raise ConflictError(f"POLIB-0001: policy already exists {policy.policy_id!r}")
        self.repo.add_policy(
            policy.policy_id,
            policy.title,
            category=policy.category,
            version=policy.version,
            content=policy.content,
            status=policy.status,
            mandatory=policy.mandatory,
            owner=policy.owner,
        )
        self.repo.add_audit("system", "publish_policy", policy.policy_id, details={"title": policy.title})
        return policy.to_dict()

    def list_policies(self, *, category: Optional[str] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
        return [row.to_dict() for row in self.repo.list_policies(category=category, status=status)]

    def get_policy(self, policy_id: str) -> Optional[Dict[str, Any]]:
        row = self.repo.get_policy(policy_id)
        return row.to_dict() if row else None

    def retire_policy(self, policy_id: str) -> Dict[str, Any]:
        row = self.repo.get_policy(policy_id)
        if row is None:
            raise NotFoundError(f"POLIB-0002: unknown policy {policy_id!r}")
        self.repo.update_policy(policy_id, status="retired")
        self.repo.add_audit("system", "retire_policy", policy_id)
        return self.repo.get_policy(policy_id).to_dict()

    # -- compliance controls -------------------------------------------------
    def add_control(
        self,
        control_id: str,
        policy_id: str,
        description: str,
        *,
        severity: str = "medium",
        frequency: str = "monthly",
    ) -> Dict[str, Any]:
        control = ComplianceControl(control_id, policy_id, description, severity=severity, frequency=frequency)
        if self.repo.get_control(control.control_id) is not None:
            raise ConflictError(f"GOV-0001: control already exists {control.control_id!r}")
        self.repo.add_control(
            control.control_id,
            control.policy_id,
            control.description,
            severity=control.severity,
            frequency=control.frequency,
        )
        self.repo.add_audit("system", "add_control", control.control_id, details={"policy_id": control.policy_id})
        return control.to_dict()

    def list_controls(self) -> List[Dict[str, Any]]:
        return [row.to_dict() for row in self.repo.list_controls()]

    # -- compliance runs (scorecards) ---------------------------------------
    def run_compliance(self, franchise_id: str, results: Dict[str, bool]) -> Dict[str, Any]:
        if not franchise_id or not franchise_id.strip():
            raise ValueError("GOV-0002: franchise_id cannot be empty")
        check = ComplianceCheck()
        for control_id, passed in results.items():
            if self.repo.get_control(control_id) is None:
                raise ValueError(f"GOV-0003: unknown control {control_id!r}")
            check.record(control_id, passed)
            self.repo.add_result(franchise_id.strip(), control_id, passed)
        self.repo.add_audit(
            "system",
            "run_compliance",
            franchise_id.strip(),
            details={"passed": check.passed_count(), "failed": check.failed_count()},
        )
        return check.to_dict()

    def compliance_summary(self, franchise_id: str) -> Dict[str, Any]:
        check = ComplianceCheck()
        for row in self.repo.results_for(franchise_id):
            check.record(row.control_id, row.passed, notes=row.notes)
        data = check.to_dict()
        data["franchise_id"] = franchise_id
        return data

    # -- rules & audit ------------------------------------------------------
    def evaluate_rules(self, rules: List[Dict[str, Any]], context: Dict[str, Any]) -> List[Dict[str, Any]]:
        engine = GovernanceRuleEngine()
        for rule in rules:
            engine.add_rule(rule["name"], [condition(rule["field"], rule["operator"], rule["value"])], action=rule.get("action", "escalate"))
        return engine.evaluate(context)

    def audit_logs(self) -> List[Dict[str, Any]]:
        return [row.to_dict() for row in self.repo.audit_logs()]
