"""Tests for M16 Water Operations — water_source."""

from __future__ import annotations

import unittest

from modules.m16_water.water_source import WaterSource


class WaterSourceTests(unittest.TestCase):
    def test_create(self) -> None:
        source = WaterSource("ws1", "Borewell 1", tds="450")
        self.assertEqual(source.tds, 450)

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            WaterSource("ws1", "X", source_type="nope")


if __name__ == "__main__":
    unittest.main()
