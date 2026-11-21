"""Tests for M41 Loans — emi_schedule."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m41_loans.emi_schedule import EmiSchedule


class EmiScheduleTests(unittest.TestCase):
    def test_amortization_schedule(self) -> None:
        schedule = EmiSchedule("100000", "12", 12)
        self.assertGreater(schedule.emi_amount(), Decimal("0"))
        self.assertGreater(schedule.total_interest(), Decimal("0"))
        self.assertEqual(len(schedule.installments()), 12)
        self.assertEqual(schedule.installments()[-1]["outstanding"], "0.00")

    def test_zero_interest(self) -> None:
        schedule = EmiSchedule("12000", "0", 12)
        self.assertEqual(schedule.emi_amount(), Decimal("1000.00"))
        self.assertEqual(schedule.total_interest(), Decimal("0.00"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            EmiSchedule("0", "12", 12)
        with self.assertRaises(ValueError):
            EmiSchedule("1000", "-1", 12)
        with self.assertRaises(ValueError):
            EmiSchedule("1000", "12", 0)


if __name__ == "__main__":
    unittest.main()
