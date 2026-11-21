"""Tests for M38 Accounting — day_close."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m38_accounting.day_close import DayClose


class DayCloseTests(unittest.TestCase):
    def test_reconcile(self) -> None:
        close = DayClose()
        close.record_cash_sale("1000")
        close.record_cash_payment("200")
        self.assertEqual(close.expected_cash, Decimal("800"))
        close.set_actual_cash("800")
        self.assertTrue(close.is_balanced)
        self.assertEqual(close.variance, Decimal("0"))

    def test_variance(self) -> None:
        close = DayClose()
        close.record_cash_sale("1000")
        close.set_actual_cash("950")
        self.assertEqual(close.variance, Decimal("-50"))
        self.assertFalse(close.is_balanced)

    def test_close_status(self) -> None:
        close = DayClose()
        close.close()
        self.assertEqual(close.status, "closed")


if __name__ == "__main__":
    unittest.main()
