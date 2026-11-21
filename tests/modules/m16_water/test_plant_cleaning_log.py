"""Tests for M16 Water Operations — plant_cleaning_log."""

from __future__ import annotations

import unittest

from modules.m16_water.plant_cleaning_log import PlantCleaningLog


class PlantCleaningLogTests(unittest.TestCase):
    def test_log(self) -> None:
        log = PlantCleaningLog()
        log.log("wp1", "Filling area", notes="daily")
        self.assertEqual(len(log.entries_for("wp1")), 1)

    def test_empty_plant_raises(self) -> None:
        log = PlantCleaningLog()
        with self.assertRaises(ValueError):
            log.log("  ", "area")


if __name__ == "__main__":
    unittest.main()
