"""Tests for M10 Weighing — weight_record."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m10_weighing.weight_record import WeightRecordLog


class WeightRecordLogTests(unittest.TestCase):
    def test_record_and_latest(self) -> None:
        log = WeightRecordLog()
        log.record("item1", "2.1")
        log.record("item1", "2.2")
        self.assertEqual(log.latest("item1").weight, Decimal("2.2"))

    def test_negative_raises(self) -> None:
        log = WeightRecordLog()
        with self.assertRaises(ValueError):
            log.record("item1", "-1")


if __name__ == "__main__":
    unittest.main()
