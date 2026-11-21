"""Tests for M16 Water Operations — water_type_config."""

from __future__ import annotations

import unittest

from modules.m16_water.water_type_config import WaterTypeConfig


class WaterTypeConfigTests(unittest.TestCase):
    def test_create(self) -> None:
        config = WaterTypeConfig("t1", "Alkaline", ph_target="8.5", tds_target="120")
        self.assertEqual(config.ph_target, 8.5)

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            WaterTypeConfig("t1", "  ")


if __name__ == "__main__":
    unittest.main()
