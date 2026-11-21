"""Tests for M64 Franchise Governance — governance_service."""

from __future__ import annotations

import unittest

from modules.m03_identity.role import Role
from modules.m64_franchise_governance.compliance_control import ComplianceControl
from modules.m64_franchise_governance.governance_rule import condition
from modules.m64_franchise_governance.governance_service import GovernanceService
from modules.m64_franchise_governance.policy import Policy


class GovernanceServiceTests(unittest.TestCase):
    def test_access_control(self) -> None:
        service = GovernanceService()
        service.register_role(Role("franchise_manager", permissions=["governance:manage"]))
        service.assign_role("u1", "franchise_manager")
        self.assertTrue(service.can_govern("u1"))
        self.assertFalse(service.can_govern("u2"))

    def test_publish_and_evaluate_rule(self) -> None:
        service = GovernanceService()
        service.publish_policy(Policy("P1", "Brand Usage"))
        self.assertEqual(service.get_policy("P1").title, "Brand Usage")
        service.add_rule("high_fee", [condition("amount", "gte", "100000")], action="escalate")
        self.assertEqual(service.evaluate({"amount": "100000"}), [{"name": "high_fee", "action": "escalate"}])

    def test_run_compliance(self) -> None:
        service = GovernanceService()
        service.add_control(ComplianceControl("C1", "P1", "Submit GST returns"))
        check = service.run_compliance("F1", {"C1": True})
        self.assertTrue(check.is_compliant())

    def test_unknown_control_raises(self) -> None:
        service = GovernanceService()
        with self.assertRaises(ValueError):
            service.run_compliance("F1", {"NOPE": True})

    def test_duplicate_control_raises(self) -> None:
        service = GovernanceService()
        service.add_control(ComplianceControl("C1", "P1", "Desc"))
        with self.assertRaises(ValueError):
            service.add_control(ComplianceControl("C1", "P2", "Desc"))


if __name__ == "__main__":
    unittest.main()
