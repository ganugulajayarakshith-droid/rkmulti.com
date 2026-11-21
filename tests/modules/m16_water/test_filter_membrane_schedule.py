"""Tests for M16 Water Operations — filter_membrane_schedule."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m16_water.filter_membrane_schedule import FilterMembraneSchedule


class FilterMembraneScheduleTests(unittest.TestCase):
    def test_due(self) -> None:
        schedule = FilterMembraneSchedule("f1", installed_date="2026-01-01", replacement_interval_days=90)
        self.assertEqual(schedule.next_due_date(), dt.date(2026, 4, 1))
        self.assertTrue(schedule.is_due(dt.date(2026, 4, 2)))
        self.assertFalse(schedule.is_due(dt.date(2026, 3, 1)))

    def test_invalid_interval_raises(self) -> None:
        with self.assertRaises(ValueError):
            FilterMembraneSchedule("f1", installed_date="2026-01-01", replacement_interval_days=0)


if __name__ == "__main__":
    unittest.main()
