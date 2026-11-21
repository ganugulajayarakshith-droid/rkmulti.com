"""Tests for M12 Order Management — order_schedule."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m12_order.order_schedule import OrderSchedule


class OrderScheduleTests(unittest.TestCase):
    def test_schedule_and_reschedule(self) -> None:
        schedule = OrderSchedule("o1", scheduled_date="2026-10-20", slot="morning")
        self.assertTrue(schedule.is_scheduled)
        schedule.reschedule(scheduled_date="2026-10-21", slot="evening")
        self.assertEqual(schedule.scheduled_date, dt.date(2026, 10, 21))
        self.assertEqual(schedule.slot, "evening")

    def test_not_scheduled(self) -> None:
        self.assertFalse(OrderSchedule("o1").is_scheduled)


if __name__ == "__main__":
    unittest.main()
