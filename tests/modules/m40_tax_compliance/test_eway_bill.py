"""Tests for M40 Tax — eway_bill."""

from __future__ import annotations

import unittest

from modules.m40_tax_compliance.eway_bill import EwayBill


class EwayBillTests(unittest.TestCase):
    def test_threshold(self) -> None:
        self.assertTrue(EwayBill("s1", "r1", "60000").requires_eway_bill())
        self.assertFalse(EwayBill("s1", "r1", "40000").requires_eway_bill())

    def test_cancel(self) -> None:
        bill = EwayBill("s1", "r1", "60000")
        bill.cancel()
        self.assertEqual(bill.status, "cancelled")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            EwayBill("", "r1", "100")
        with self.assertRaises(ValueError):
            EwayBill("s1", "r1", "0")


if __name__ == "__main__":
    unittest.main()
