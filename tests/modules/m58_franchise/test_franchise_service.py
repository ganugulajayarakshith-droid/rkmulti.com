"""Tests for M58 Franchise Management — franchise_service."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m58_franchise.franchise import Franchise
from modules.m58_franchise.franchise_agreement import FranchiseAgreement
from modules.m58_franchise.franchise_service import FranchiseService
from modules.m58_franchise.royalty import RoyaltyCalculator


class FranchiseServiceTests(unittest.TestCase):
    def test_register_and_health(self) -> None:
        service = FranchiseService()
        service.register(Franchise("F1", "West Franchise"))
        service.set_agreement(FranchiseAgreement("A1", "F1", royalty_rate="5", status="active"))
        health = service.health("F1")
        self.assertTrue(health["has_agreement"])
        self.assertEqual(health["agreement_status"], "active")

    def test_duplicate_register_raises(self) -> None:
        service = FranchiseService()
        service.register(Franchise("F1", "West Franchise"))
        with self.assertRaises(ValueError):
            service.register(Franchise("F1", "Duplicate"))

    def test_royalty_due(self) -> None:
        service = FranchiseService()
        service.register(Franchise("F1", "West Franchise"))
        service.set_royalty("F1", RoyaltyCalculator("5"))
        self.assertEqual(service.royalty_due("F1", "10000"), Decimal("500.00"))

    def test_royalty_without_calculator_raises(self) -> None:
        service = FranchiseService()
        service.register(Franchise("F1", "West Franchise"))
        with self.assertRaises(ValueError):
            service.royalty_due("F1", "10000")

    def test_charge_fee_and_audit(self) -> None:
        service = FranchiseService()
        service.register(Franchise("F1", "West Franchise"))
        service.charge_fee("F1", "initial", "100000")
        self.assertEqual(service.fees_due("F1"), Decimal("100000"))
        self.assertGreater(len(service._audit), 0)

    def test_unknown_franchise_raises(self) -> None:
        service = FranchiseService()
        with self.assertRaises(ValueError):
            service.health("NOPE")


if __name__ == "__main__":
    unittest.main()
