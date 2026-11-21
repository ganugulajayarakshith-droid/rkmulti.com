"""Tests for M37 Subscription — referral."""

from __future__ import annotations

import unittest

from modules.m37_subscription.referral import Referral, ReferralStore


class ReferralTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        referral = Referral("c1", "c2", reward_credit="50")
        self.assertEqual(referral.status, "pending")
        referral.complete()
        referral.reward()
        self.assertEqual(referral.status, "rewarded")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Referral("", "c2")
        with self.assertRaises(ValueError):
            Referral("c1", "c1")
        with self.assertRaises(ValueError):
            Referral("c1", "c2", status="bogus")


class ReferralStoreTests(unittest.TestCase):
    def test_add_and_query(self) -> None:
        store = ReferralStore()
        store.add(Referral("c1", "c2"))
        store.add(Referral("c1", "c3"))
        self.assertEqual(len(store), 2)
        self.assertEqual(len(store.for_referrer("c1")), 2)
        self.assertEqual(len(store.pending()), 2)


if __name__ == "__main__":
    unittest.main()
