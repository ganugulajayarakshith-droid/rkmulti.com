"""Tests for M16 Water Operations — water_plant."""

from __future__ import annotations

import unittest

from modules.m16_water.water_plant import WaterPlant


class WaterPlantTests(unittest.TestCase):
    def test_create(self) -> None:
        plant = WaterPlant("wp1", "RO Plant", capacity_per_day="1000")
        self.assertEqual(plant.capacity_per_day, 1000)

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            WaterPlant("wp1", "  ")


if __name__ == "__main__":
    unittest.main()
