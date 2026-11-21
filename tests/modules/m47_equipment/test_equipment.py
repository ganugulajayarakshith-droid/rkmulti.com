"""Tests for M47 Equipment — equipment."""

from __future__ import annotations

import unittest

from modules.m47_equipment.equipment import Equipment


class EquipmentTests(unittest.TestCase):
    def test_create(self) -> None:
        equipment = Equipment("Digital Scale", "scale", "15000")
        self.assertEqual(equipment.to_dict()["cost"], "15000")

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            Equipment("X", "spaceship", "1")

    def test_negative_cost_raises(self) -> None:
        with self.assertRaises(ValueError):
            Equipment("X", "scale", "-1")


if __name__ == "__main__":
    unittest.main()
