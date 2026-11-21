"""Tests for M22 Worker — leave_request."""

from __future__ import annotations

import unittest

from modules.m22_worker.leave_request import LeaveRequest


class LeaveRequestTests(unittest.TestCase):
    def test_duration_and_approve(self) -> None:
        leave = LeaveRequest(None, "e1", start_date="2026-10-01", end_date="2026-10-03")
        self.assertEqual(leave.duration_days(), 3)
        leave.approve()
        self.assertEqual(leave.status, "approved")

    def test_invalid_dates_raise(self) -> None:
        with self.assertRaises(ValueError):
            LeaveRequest(None, "e1", start_date="2026-10-03", end_date="2026-10-01")


if __name__ == "__main__":
    unittest.main()
