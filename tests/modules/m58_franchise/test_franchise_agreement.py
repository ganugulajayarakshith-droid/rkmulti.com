"""Tests for M58 Franchise Management — franchise_agreement."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m58_franchise.franchise_agreement import FranchiseAgreement


class FranchiseAgreementTests(unittest.TestCase):
    def test_create(self) -> None:
        agreement = FranchiseAgreement("A1", "F1", royalty_rate="5", upfront_fee="100000")
        self.assertEqual(agreement.royalty_rate, Decimal("5"))
        self.assertEqual(agreement.upfront_fee, Decimal("100000"))

    def test_invalid_royalty_rate(self) -> None:
        with self.assertRaises(ValueError):
            FranchiseAgreement("A1", "F1", royalty_rate="101")

    def test_negative_fee_raises(self) -> None:
        with self.assertRaises(ValueError):
            FranchiseAgreement("A1", "F1", royalty_rate="5", upfront_fee="-1")

    def test_active_on(self) -> None:
        agreement = FranchiseAgreement(
            "A1", "F1", royalty_rate="5",
            start_date="2024-01-01", end_date="2024-12-31", status="active",
        )
        self.assertTrue(agreement.is_active_on("2024-06-01"))
        self.assertFalse(agreement.is_active_on("2025-06-01"))

    def test_draft_is_not_active(self) -> None:
        agreement = FranchiseAgreement("A1", "F1", royalty_rate="5", start_date="2024-01-01")
        self.assertFalse(agreement.is_active_on("2024-06-01"))


if __name__ == "__main__":
    unittest.main()
