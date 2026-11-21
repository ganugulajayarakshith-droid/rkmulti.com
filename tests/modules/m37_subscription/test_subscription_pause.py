"""Tests for M37 Subscription — subscription_pause."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m37_subscription.subscription import Subscription
from modules.m37_subscription.subscription_pause import SubscriptionPause


class SubscriptionPauseTests(unittest.TestCase):
    def _subscription(self) -> Subscription:
        return Subscription("c1", "water", "ro_water", "2", "can", "weekly")

    def test_pause_and_resume(self) -> None:
        subscription = self._subscription()
        service = SubscriptionPause()
        record = service.pause(subscription, reason="on vacation", until=dt.date(2024, 2, 1))
        self.assertTrue(service.is_paused(subscription))
        service.resume(subscription)
        self.assertTrue(subscription.is_active())
        self.assertIsNotNone(record.resumed_at)

    def test_pause_inactive_raises(self) -> None:
        subscription = self._subscription()
        subscription.cancel()
        with self.assertRaises(ValueError):
            SubscriptionPause().pause(subscription, reason="x")

    def test_resume_non_paused_raises(self) -> None:
        subscription = self._subscription()
        with self.assertRaises(ValueError):
            SubscriptionPause().resume(subscription)


if __name__ == "__main__":
    unittest.main()
