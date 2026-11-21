"""Tests for M40 Tax — tds_record."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m40_tax_compliance.tds_record import TdsRecord


class TdsRecordTests(unittest.TestCase):
    def test_tds_amount(self) -> None:
        record = TdsRecord("p1", "10000", "1", section="194C")
        self.assertEqual(record.tds_amount, Decimal("100.00"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            TdsRecord("", "100", "1")
        with self.assertRaises(ValueError):
            TdsRecord("p1", "0", "1")


if __name__ == "__main__":
    unittest.main()
