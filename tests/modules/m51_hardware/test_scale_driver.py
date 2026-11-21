"""Tests for M51 Hardware — scale_driver."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m51_hardware.scale_driver import ScaleDriver


class ScaleDriverTests(unittest.TestCase):
    def test_net_weight(self) -> None:
        scale = ScaleDriver("s1")
        scale.read("0.5")
        scale.tare()
        self.assertEqual(scale.net("2.7"), Decimal("2.2"))

    def test_negative_weight_raises(self) -> None:
        with self.assertRaises(ValueError):
            ScaleDriver("s1").read("-1")

    def test_tare_without_reading_raises(self) -> None:
        with self.assertRaises(ValueError):
            ScaleDriver("s1").tare()


if __name__ == "__main__":
    unittest.main()
