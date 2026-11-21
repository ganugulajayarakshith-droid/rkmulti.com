"""Tests for M34 Loyalty — streak."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m34_loyalty.streak import Streak


class StreakTests(unittest.TestCase):
    def test_current_streak(self) -> None:
        streak = Streak("c1")
        for day in (1, 2, 3):
            streak.record_activity(dt.date(2024, 1, day))
        self.assertEqual(streak.current_streak(dt.date(2024, 1, 3)), 3)

    def test_broken_streak(self) -> None:
        streak = Streak("c1")
        streak.record_activity(dt.date(2024, 1, 1))
        streak.record_activity(dt.date(2024, 1, 2))
        streak.record_activity(dt.date(2024, 1, 5))
        self.assertEqual(streak.current_streak(dt.date(2024, 1, 5)), 1)
        self.assertEqual(streak.best_streak(), 2)

    def test_current_streak_ignores_today_if_inactive(self) -> None:
        streak = Streak("c1")
        streak.record_activity(dt.date(2024, 1, 3))
        streak.record_activity(dt.date(2024, 1, 4))
        self.assertEqual(streak.current_streak(dt.date(2024, 1, 5)), 2)


if __name__ == "__main__":
    unittest.main()
