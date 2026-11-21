"""Tests for M61 Franchise Finance — franchise_finance_service."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m43_rules_approval.approval_workflow import ApprovalWorkflow
from modules.m61_franchise_finance.franchise_finance_service import FranchiseFinanceService
from modules.m61_franchise_finance.profit_share import ProfitShareRule


class FranchiseFinanceServiceTests(unittest.TestCase):
    def test_generate_and_approve_settlement(self) -> None:
        service = FranchiseFinanceService(profit_share=ProfitShareRule())
        service.register_franchise("F1")
        service.record_income("F1", "10000")
        service.record_expense("F1", "4000", category="cogs")
        settlement = service.generate_settlement("F1", "S1")
        self.assertEqual(settlement.status, "computed")
        self.assertEqual(settlement.net_payable_to_franchisee, Decimal("2940.00"))
        service.approve_settlement("S1", "hq_finance")
        self.assertEqual(settlement.status, "approved")

    def test_approval_threshold(self) -> None:
        service = FranchiseFinanceService(
            profit_share=ProfitShareRule(),
            approval_workflow=ApprovalWorkflow([("5000", "finance_director")]),
        )
        service.register_franchise("F1")
        service.record_income("F1", "10000")
        service.generate_settlement("F1", "S1")
        self.assertTrue(service.settlement_requires_approval("S1"))
        self.assertEqual(service.settlement_approvers("S1"), ["finance_director"])

    def test_unknown_franchise_raises(self) -> None:
        service = FranchiseFinanceService()
        with self.assertRaises(ValueError):
            service.record_income("NOPE", "100")

    def test_duplicate_register_raises(self) -> None:
        service = FranchiseFinanceService()
        service.register_franchise("F1")
        with self.assertRaises(ValueError):
            service.register_franchise("F1")

    def test_mark_paid_creates_payment(self) -> None:
        service = FranchiseFinanceService(profit_share=ProfitShareRule())
        service.register_franchise("F1")
        service.record_income("F1", "10000")
        service.record_expense("F1", "4000", category="cogs")
        settlement = service.generate_settlement("F1", "S1")
        service.approve_settlement("S1", "hq_finance")
        service.mark_settlement_paid("S1")
        self.assertEqual(settlement.status, "paid")
        self.assertEqual(len(service.payments()), 1)
        self.assertEqual(service.payments()[0].amount, Decimal("2940.00"))
        self.assertEqual(service.payments()[0].method, "bank_transfer")

    def test_audit_trail(self) -> None:
        service = FranchiseFinanceService()
        service.register_franchise("F1")
        self.assertGreater(len(service._audit), 0)


if __name__ == "__main__":
    unittest.main()
