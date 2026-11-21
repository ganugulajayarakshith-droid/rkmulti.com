"""Tests for M47 Equipment — service_schedule."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m47_equipment.service_schedule import ServiceSchedule


class ServiceScheduleTests(unittest.TestCase):
    def test_due(self) -> None:
        schedule = ServiceSchedule("e1", 30, last_service=dt.date(2024, 1, 1))
        self.assertTrue(schedule.is_due(dt.date(2024, 2, 1)))
        self.assertEqual(schedule.days_overdue(dt.date(2024, 2, 5)), 5)

    def test_not_due_without_service(self) -> None:
        schedule = ServiceSchedule("e1", 30)
        self.assertFalse(schedule.is_due(dt.date(2024, 2, 1)))

    def test_record_service(self) -> None:
        schedule = ServiceSchedule("e1", 30, last_service=dt.date(2024, 1, 1))
        schedule.record_service(dt.date(2024, 2, 1))
        self.assertFalse(schedule.is_due(dt.date(2024, 2, 1)))


if __name__ == "__main__":
    unittest.main()
