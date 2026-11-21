"""Tests for M58 Franchise Management — franchisee_onboarding."""

from __future__ import annotations

import unittest

from modules.m58_franchise.franchisee_onboarding import FranchiseeOnboarding


class FranchiseeOnboardingTests(unittest.TestCase):
    def test_approve_then_advance_to_live(self) -> None:
        onboarding = FranchiseeOnboarding("APP1", "F1", application_fee="50000")
        onboarding.advance()  # applied -> due_diligence
        onboarding.approve_application("hq_manager")
        self.assertEqual(onboarding.stage, "approved")
        onboarding.advance()  # agreement_signed
        onboarding.advance()  # training
        onboarding.advance()  # live
        self.assertTrue(onboarding.is_live)

    def test_reject_application(self) -> None:
        onboarding = FranchiseeOnboarding("APP1", "F1")
        onboarding.reject_application("hq_manager", "bad credit")
        self.assertEqual(onboarding.stage, "rejected")
        self.assertEqual(onboarding.approval_status, "rejected")

    def test_approve_from_live_raises(self) -> None:
        onboarding = FranchiseeOnboarding("APP1", "F1", stage="live")
        with self.assertRaises(ValueError):
            onboarding.approve_application("hq_manager")

    def test_advance_from_live_raises(self) -> None:
        onboarding = FranchiseeOnboarding("APP1", "F1", stage="live")
        with self.assertRaises(ValueError):
            onboarding.advance()

    def test_invalid_stage_raises(self) -> None:
        with self.assertRaises(ValueError):
            FranchiseeOnboarding("APP1", "F1", stage="mystery")

    def test_invalid_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            FranchiseeOnboarding("  ", "F1")


if __name__ == "__main__":
    unittest.main()
