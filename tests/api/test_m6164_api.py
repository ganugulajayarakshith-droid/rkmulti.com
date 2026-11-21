"""API endpoint tests for the M61-M64 routers.

These exercise the FastAPI handler functions directly (schemas -> services ->
repositories -> SQLite), which keeps the suite hermetic without requiring the
``httpx`` transport dependency.
"""

from __future__ import annotations

import unittest

from fastapi import HTTPException
from sqlalchemy.orm import sessionmaker

from api.v1 import analytics as analytics_api
from api.v1 import franchise_finance as ff_api
from api.v1 import governance as gov_api
from api.v1 import territories as terr_api
from core import database
from core.schemas.analytics import (
    AnalyticsExpenseRequest,
    AnalyticsIncomeRequest,
    BranchMetricRequest,
    ScorecardRequest,
)
from core.schemas.franchise_finance import (
    ExpenseRequest,
    FranchiseCreateRequest,
    IncomeRequest,
    ReconcileRequest,
    SettlementApproveRequest,
    SettlementGenerateRequest,
)
from core.schemas.governance import (
    ComplianceControlCreateRequest,
    ComplianceRunRequest,
    PolicyCreateRequest,
    RuleCreateRequest,
    RuleEvaluateRequest,
)
from core.schemas.territory import (
    DeliveryZoneCreateRequest,
    ServiceabilityRequest,
    ServiceAreaCreateRequest,
)


def _session():
    engine = database.create_engine_from_url("sqlite://")
    database.init_schema(engine=engine)
    return sessionmaker(bind=engine)()


class FranchiseFinanceApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_register_and_settlement_flow(self) -> None:
        self.assertEqual(ff_api.register_franchise(FranchiseCreateRequest(franchise_id="F1"), db=self.db)["franchise_id"], "F1")
        ff_api.record_income("F1", IncomeRequest(amount="10000"), db=self.db)
        ff_api.record_expense("F1", ExpenseRequest(amount="4000", category="cogs"), db=self.db)
        settlement = ff_api.generate_settlement("F1", SettlementGenerateRequest(settlement_id="S1"), db=self.db)
        self.assertEqual(settlement["status"], "computed")
        self.assertEqual(settlement["net_payable_to_franchisee"], "2940.00")
        ff_api.approve_settlement("S1", SettlementApproveRequest(approver_id="hq"), db=self.db)
        ff_api.pay_settlement("S1", db=self.db)
        self.assertEqual(ff_api.get_settlement("S1", db=self.db)["status"], "paid")

    def test_duplicate_franchise_conflict(self) -> None:
        ff_api.register_franchise(FranchiseCreateRequest(franchise_id="F1"), db=self.db)
        with self.assertRaises(HTTPException) as ctx:
            ff_api.register_franchise(FranchiseCreateRequest(franchise_id="F1"), db=self.db)
        self.assertEqual(ctx.exception.status_code, 409)

    def test_unknown_franchise_not_found(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            ff_api.record_income("NOPE", IncomeRequest(amount="10"), db=self.db)
        self.assertEqual(ctx.exception.status_code, 404)

    def test_reconcile(self) -> None:
        result = ff_api.reconcile_settlements(
            ReconcileRequest(expected={"S1": "2940.00"}, actual={"S1": "2940.00"}), db=self.db
        )
        self.assertTrue(result["is_reconciled"])


class TerritoryApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_area_zone_and_serviceability(self) -> None:
        terr_api.create_service_area(
            ServiceAreaCreateRequest(area_id="A1", name="West", pincodes=["500001"]), db=self.db
        )
        terr_api.create_delivery_zone(
            DeliveryZoneCreateRequest(zone_id="Z1", branch_code="B001", service_area_id="A1"), db=self.db
        )
        result = terr_api.check_serviceability(ServiceabilityRequest(pincode="500001"), db=self.db)
        self.assertTrue(result["serviceable"])
        self.assertEqual(result["zone_id"], "Z1")
        self.assertEqual(terr_api.coverage_summary(db=self.db)["active_zones"], ["Z1"])

    def test_unknown_zone_not_found(self) -> None:
        with self.assertRaises(HTTPException) as ctx:
            terr_api.get_delivery_zone("NOPE", db=self.db)
        self.assertEqual(ctx.exception.status_code, 404)


class AnalyticsApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_metrics_and_report(self) -> None:
        analytics_api.set_metric("B001", BranchMetricRequest(branch_code="B001", name="revenue", value="1000"), db=self.db)
        analytics_api.set_metric("B002", BranchMetricRequest(branch_code="B002", name="revenue", value="3000"), db=self.db)
        overview = analytics_api.metric_overview("revenue", db=self.db)
        self.assertEqual(overview["total"], "4000")
        self.assertEqual(analytics_api.compare_metric("revenue", db=self.db)["best"], "B002")
        analytics_api.record_income(AnalyticsIncomeRequest(amount="10000", business_line="veg"), db=self.db)
        analytics_api.record_expense(AnalyticsExpenseRequest(amount="4000", category="cogs", business_line="veg"), db=self.db)
        report = analytics_api.consolidated_report(db=self.db)
        self.assertEqual(report["net_profit"], "6000")

    def test_scorecard(self) -> None:
        analytics_api.set_metric("B001", BranchMetricRequest(branch_code="B001", name="revenue", value="1000"), db=self.db)
        analytics_api.set_metric("B001", BranchMetricRequest(branch_code="B001", name="orders", value="50"), db=self.db)
        result = analytics_api.score_branch("B001", ScorecardRequest(weights={"revenue": "2", "orders": "1"}), db=self.db)
        self.assertEqual(result["score"], "2050.00")


class GovernanceApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = _session()

    def tearDown(self) -> None:
        self.db.close()

    def test_policy_and_compliance(self) -> None:
        gov_api.publish_policy(
            PolicyCreateRequest(policy_id="P1", title="Brand", category="brand", mandatory=True), db=self.db
        )
        self.assertEqual(gov_api.get_policy("P1", db=self.db)["title"], "Brand")
        gov_api.add_control(
            ComplianceControlCreateRequest(control_id="C1", policy_id="P1", description="Submit GST"), db=self.db
        )
        result = gov_api.run_compliance(ComplianceRunRequest(franchise_id="F1", results={"C1": True}), db=self.db)
        self.assertTrue(result["is_compliant"])
        self.assertEqual(gov_api.retire_policy("P1", db=self.db)["status"], "retired")

    def test_duplicate_policy_conflict(self) -> None:
        gov_api.publish_policy(PolicyCreateRequest(policy_id="P1", title="Brand"), db=self.db)
        with self.assertRaises(HTTPException) as ctx:
            gov_api.publish_policy(PolicyCreateRequest(policy_id="P1", title="Dup"), db=self.db)
        self.assertEqual(ctx.exception.status_code, 409)

    def test_evaluate_rules_and_audit(self) -> None:
        request = RuleEvaluateRequest(
            rules=[RuleCreateRequest(name="high_fee", field="amount", operator="gte", value="100000", action="escalate")],
            context={"amount": "150000"},
        )
        self.assertEqual(gov_api.evaluate_rules(request, db=self.db), [{"name": "high_fee", "action": "escalate"}])
        gov_api.publish_policy(PolicyCreateRequest(policy_id="P1", title="Brand"), db=self.db)
        self.assertGreater(gov_api.audit_logs(db=self.db)["count"], 0)


if __name__ == "__main__":
    unittest.main()

