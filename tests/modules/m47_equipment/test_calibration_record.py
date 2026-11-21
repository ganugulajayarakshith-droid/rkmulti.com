"""Tests for M47 Equipment — calibration_record."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m47_equipment.calibration_record import CalibrationRecord


class CalibrationRecordTests(unittest.TestCase):
    def test_valid(self) -> None:
        record = CalibrationRecord("e1", "pass", calibrated_on=dt.date(2024, 1, 1), valid_days=180)
        self.assertTrue(record.is_valid(dt.date(2024, 6, 1)))
        self.assertTrue(record.is_due(dt.date(2024, 7, 1)))

    def test_fail_not_valid(self) -> None:
        record = CalibrationRecord("e1", "fail", calibrated_on=dt.date(2024, 1, 1))
        self.assertFalse(record.is_valid(dt.date(2024, 1, 2)))

    def test_invalid_result_raises(self) -> None:
        with self.assertRaises(ValueError):
            CalibrationRecord("e1", "maybe")


if __name__ == "__main__":
    unittest.main()
