"""Tests for M37 Subscription — subscription_schedule."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m37_subscription.subscription_schedule import SubscriptionSchedule


class SubscriptionScheduleTests(unittest.TestCase):
    def test_next_dates_weekly(self) -> None:
        schedule = SubscriptionSchedule("weekly")
        self.assertEqual(schedule.interval_days, 7)
        self.assertEqual(
            schedule.next_dates(dt.date(2024, 1, 1), 3),
            [dt.date(2024, 1, 8), dt.date(2024, 1, 15), dt.date(2024, 1, 22)],
        )

    def test_monthly_interval(self) -> None:
        schedule = SubscriptionSchedule("monthly")
        self.assertEqual(schedule.interval_days, 30)

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            SubscriptionSchedule("yearly")
        with self.assertRaises(ValueError):
            SubscriptionSchedule("weekly").next_dates(dt.date(2024, 1, 1), -1)


if __name__ == "__main__":
    unittest.main()
