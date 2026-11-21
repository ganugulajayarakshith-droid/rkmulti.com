"""Tests for M22 Worker — attendance."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m22_worker.attendance import Attendance


class AttendanceTests(unittest.TestCase):
    def test_total_hours(self) -> None:
        attendance = Attendance()
        attendance.mark("e1", "2026-10-01", hours="8")
        attendance.mark("e1", "2026-10-02", hours="6")
        self.assertEqual(attendance.total_hours("e1"), Decimal("14"))

    def test_invalid_status_raises(self) -> None:
        attendance = Attendance()
        with self.assertRaises(ValueError):
            attendance.mark("e1", "2026-10-01", status="nope")


if __name__ == "__main__":
    unittest.main()
