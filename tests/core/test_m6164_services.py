"""Tests for M61-M64 persistence-aware services."""

from __future__ import annotations

import unittest

from sqlalchemy.orm import sessionmaker

from core import database
from core.services import (
    ConsolidatedAnalyticsService,
    FranchiseFinanceService,
    GovernanceComplianceService,
    TerritoryManagementService,
)
from core.services.exceptions import ConflictError, NotFoundError


def _session():
    engine = database.create_engine_from_url("sqlite://")
    database.init_schema(engine=engine)
    return sessionmaker(bind=engine)()


class FranchiseFinanceServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.service = FranchiseFinanceService(_session())

    def test_register_and_settlement_lifecycle(self) -> None:
        self.service.register_franchise("F1")
        self.service.record_income("F1", "10000")
        self.service.record_expense("F1", "4000", "cogs")
        summary = self.service.ledger_summary("F1")
        self.assertEqual(summary["net_profit"], "6000")
        settlement = self.service.generate_settlement("F1", "S1")
        self.assertEqual(settlement["status"], "computed")
        self.assertEqual(settlement["franchisee_share"], "2940.00")
        self.service.approve_settlement("S1", "hq_finance")
        self.service.mark_settlement_paid("S1")
        self.assertEqual(self.service.get_settlement("S1")["status"], "paid")

    def test_duplicate_register_conflict(self) -> None:
        self.service.register_franchise("F1")
        with self.assertRaises(ConflictError):
            self.service.register_franchise("F1")

    def test_unknown_franchise_not_found(self) -> None:
        with self.assertRaises(NotFoundError):
            self.service.record_income("NOPE", "100")

    def test_reconcile(self) -> None:
        result = self.service.reconcile({"S1": "2940.00"}, {"S1": "2940.00"})
        self.assertTrue(result["is_reconciled"])


class TerritoryManagementServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.service = TerritoryManagementService(_session())
        self.service.create_area("A1", "West", pincodes=["500001"], cities=["Hyderabad"])
        self.service.create_zone("Z1", "B001", "A1")

    def test_serviceable(self) -> None:
        result = self.service.serviceability(pincode="500001")
        self.assertTrue(result["serviceable"])
        self.assertEqual(result["zone_id"], "Z1")

    def test_not_serviceable(self) -> None:
        result = self.service.serviceability(pincode="999999")
        self.assertFalse(result["serviceable"])

    def test_active_zones(self) -> None:
        self.assertEqual(self.service.active_zones(), ["Z1"])

    def test_create_invalid_area_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.service.create_area("A2", "East", pincodes=["123"])


class ConsolidatedAnalyticsServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.service = ConsolidatedAnalyticsService(_session())
        self.service.set_metric("B001", "revenue", "1000")
        self.service.set_metric("B002", "revenue", "3000")

    def test_totals_and_compare(self) -> None:
        self.assertEqual(self.service.metric_total("revenue"), "4000")
        self.assertEqual(self.service.compare("revenue")["best"], "B002")

    def test_report(self) -> None:
        self.service.record_income("10000", business_line="veg")
        self.service.record_expense("4000", category="cogs", business_line="veg")
        report = self.service.report()
        self.assertEqual(report["total_income"], "10000")
        self.assertEqual(report["net_profit"], "6000")

    def test_scorecard(self) -> None:
        self.service.set_metric("B001", "orders", "50")
        result = self.service.score("B001", {"revenue": "2", "orders": "1"})
        self.assertEqual(result["score"], "2050.00")


class GovernanceComplianceServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.service = GovernanceComplianceService(_session())

    def test_policy_lifecycle(self) -> None:
        self.service.publish_policy("P1", "Brand", category="brand", mandatory=True)
        self.assertEqual(self.service.get_policy("P1")["title"], "Brand")
        self.service.retire_policy("P1")
        self.assertEqual(self.service.get_policy("P1")["status"], "retired")

    def test_compliance_scorecard(self) -> None:
        self.service.add_control("C1", "P1", "Submit GST returns")
        result = self.service.run_compliance("F1", {"C1": True})
        self.assertTrue(result["is_compliant"])
        self.assertEqual(self.service.compliance_summary("F1")["passed"], 1)

    def test_evaluate_rules(self) -> None:
        matches = self.service.evaluate_rules(
            [{"name": "high_fee", "field": "amount", "operator": "gte", "value": "100000", "action": "escalate"}],
            {"amount": "150000"},
        )
        self.assertEqual(matches, [{"name": "high_fee", "action": "escalate"}])

    def test_audit_trail(self) -> None:
        self.service.publish_policy("P1", "Brand")
        self.assertGreater(len(self.service.audit_logs()), 0)


if __name__ == "__main__":
    unittest.main()
