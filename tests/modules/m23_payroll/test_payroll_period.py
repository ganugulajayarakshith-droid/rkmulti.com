"""Tests for M23 Payroll — payroll_period."""

from __future__ import annotations

import unittest

from modules.m23_payroll.payroll_period import PayrollPeriod


class PayrollPeriodTests(unittest.TestCase):
    def test_duration_and_contains(self) -> None:
        period = PayrollPeriod("p1", start_date="2026-10-01", end_date="2026-10-31")
        self.assertEqual(period.duration_days(), 31)
        self.assertTrue(period.contains("2026-10-15"))
        self.assertFalse(period.contains("2026-11-01"))

    def test_invalid_dates_raise(self) -> None:
        with self.assertRaises(ValueError):
            PayrollPeriod("p1", start_date="2026-10-31", end_date="2026-10-01")


if __name__ == "__main__":
    unittest.main()
