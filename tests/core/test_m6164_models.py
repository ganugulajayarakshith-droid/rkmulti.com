"""Tests for M61-M64 ORM models and repositories."""

from __future__ import annotations

import unittest
from decimal import Decimal

from sqlalchemy.orm import sessionmaker

from core import database
from core import models as m
from core import repositories as repos


def _session():
    engine = database.create_engine_from_url("sqlite://")
    database.init_schema(engine=engine)
    return sessionmaker(bind=engine)()


class ModelDictTests(unittest.TestCase):
    def test_franchise_settlement_dict(self) -> None:
        row = m.FranchiseSettlement(
            settlement_id="S1",
            franchise_id="F1",
            revenue="10000",
            expenses="4000",
            franchisee_share="2940.00",
            head_office_share="3060.00",
            status="computed",
        )
        data = row.to_dict()
        self.assertEqual(data["gross_profit"], "6000.00")
        self.assertEqual(data["net_payable_to_franchisee"], "2940.00")
        self.assertEqual(data["status"], "computed")

    def test_service_area_and_zone_dict(self) -> None:
        area = m.ServiceArea(area_id="A1", name="West", pincodes=["500001"], cities=["Hyderabad"])
        self.assertEqual(area.to_dict()["pincodes"], ["500001"])
        zone = m.DeliveryZone(zone_id="Z1", branch_code="B001", service_area_id="A1", radius_km="5", sla_days=2, is_active=True)
        self.assertEqual(zone.to_dict()["radius_km"], "5")
        self.assertTrue(zone.to_dict()["is_active"])

    def test_policy_and_control_dict(self) -> None:
        policy = m.Policy(policy_id="P1", title="Brand", category="brand", mandatory=True)
        self.assertTrue(policy.to_dict()["mandatory"])
        control = m.ComplianceControl(control_id="C1", policy_id="P1", description="d", severity="critical")
        self.assertEqual(control.to_dict()["severity"], "critical")

    def test_audit_and_result_dict(self) -> None:
        audit = m.GovernanceAuditLog(actor="system", action="publish_policy", target="P1")
        self.assertEqual(audit.to_dict()["action"], "publish_policy")
        result = m.ComplianceResult(franchise_id="F1", control_id="C1", passed=True)
        self.assertTrue(result.to_dict()["passed"])


class RepositoryRoundTripTests(unittest.TestCase):
    def setUp(self) -> None:
        self.session = _session()

    def tearDown(self) -> None:
        self.session.close()

    def test_franchise_finance_round_trip(self) -> None:
        repo = repos.FranchiseFinanceRepository(self.session)
        repo.add_franchise("F1", name="West Store")
        repo.add_ledger_entry("F1", "income", "10000", business_line="veg")
        repo.add_ledger_entry("F1", "expense", "4000", category="cogs")
        self.assertEqual(repo.income_total("F1"), Decimal("10000"))
        self.assertEqual(repo.expense_total("F1"), Decimal("4000"))
        repo.save_settlement(
            "S1",
            "F1",
            revenue="10000",
            expenses="4000",
            franchisee_share="2940.00",
            head_office_share="3060.00",
            status="computed",
        )
        self.assertEqual(repo.get_settlement("S1").status, "computed")
        repo.update_settlement("S1", status="paid")
        self.assertEqual(repo.get_settlement("S1").status, "paid")

    def test_territory_round_trip(self) -> None:
        repo = repos.TerritoryRepository(self.session)
        repo.add_area("A1", "West", pincodes=["500001"], cities=["Hyderabad"])
        repo.add_zone("Z1", "B001", "A1", radius_km="5", sla_days=2)
        self.assertEqual(repo.get_area("A1").name, "West")
        self.assertEqual(repo.list_zones()[0].zone_id, "Z1")
        self.assertEqual(repo.zones_by_branch("B001")[0].service_area_id, "A1")

    def test_analytics_round_trip(self) -> None:
        repo = repos.AnalyticsRepository(self.session)
        repo.set_metric("B001", "revenue", "1000")
        repo.set_metric("B001", "revenue", "2000")  # upsert
        self.assertEqual(repo.metric_value("B001", "revenue"), Decimal("2000"))
        repo.add_entry("income", "5000", business_line="veg")
        repo.add_entry("expense", "2000", category="cogs", business_line="veg")
        self.assertEqual(repo.income_total(), Decimal("5000"))
        self.assertEqual(repo.expense_total(), Decimal("2000"))
        self.assertEqual(repo.business_line_totals()["veg"]["profit"], Decimal("3000"))

    def test_governance_round_trip(self) -> None:
        repo = repos.GovernanceRepository(self.session)
        repo.add_policy("P1", "Brand", category="brand", mandatory=True)
        repo.add_control("C1", "P1", "Submit GST", severity="critical")
        repo.add_result("F1", "C1", True)
        repo.add_audit("system", "publish_policy", "P1")
        self.assertEqual(repo.get_policy("P1").title, "Brand")
        self.assertEqual(len(repo.list_controls()), 1)
        self.assertEqual(len(repo.results_for("F1")), 1)
        self.assertEqual(len(repo.audit_logs()), 1)


if __name__ == "__main__":
    unittest.main()
