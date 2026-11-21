"""Tests for M16 Water Operations — water_batch_record."""

from __future__ import annotations

import unittest

from modules.m16_water.water_batch_record import WaterBatchRecord


class WaterBatchRecordTests(unittest.TestCase):
    def test_compliance(self) -> None:
        record = WaterBatchRecord("b1", "RO", tds="50", ph="7")
        self.assertTrue(record.is_compliant("100", "6.5", "8.5"))
        self.assertFalse(record.is_compliant("40", "6.5", "8.5"))

    def test_missing_values_not_compliant(self) -> None:
        record = WaterBatchRecord("b1", "RO")
        self.assertFalse(record.is_compliant("100", "6.5", "8.5"))


if __name__ == "__main__":
    unittest.main()
