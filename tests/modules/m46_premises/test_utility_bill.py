"""Tests for M46 Premises — utility_bill."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m46_premises.utility_bill import UtilityBill


class UtilityBillTests(unittest.TestCase):
    def test_overdue(self) -> None:
        bill = UtilityBill("p1", "electricity", "500", due_date=dt.date(2024, 1, 1))
        self.assertTrue(bill.is_overdue(dt.date(2024, 2, 1)))
        bill.mark_paid()
        self.assertFalse(bill.is_overdue(dt.date(2024, 2, 1)))

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            UtilityBill("p1", "fuel", "500")

    def test_zero_amount_raises(self) -> None:
        with self.assertRaises(ValueError):
            UtilityBill("p1", "electricity", "0")


if __name__ == "__main__":
    unittest.main()
