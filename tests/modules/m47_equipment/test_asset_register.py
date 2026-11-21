"""Tests for M47 Equipment — asset_register."""

from __future__ import annotations

import unittest

from modules.m47_equipment.asset_register import AssetRegister
from modules.m47_equipment.equipment import Equipment


class AssetRegisterTests(unittest.TestCase):
    def test_total_value(self) -> None:
        register = AssetRegister()
        register.add(Equipment("Scale", "scale", "1000"))
        register.add(Equipment("Dryer", "dryer", "2000"))
        self.assertEqual(register.total_value(), 3000)
        self.assertEqual(len(register), 2)

    def test_unknown_raises(self) -> None:
        with self.assertRaises(KeyError):
            AssetRegister().get("missing")

    def test_wrong_type_raises(self) -> None:
        with self.assertRaises(TypeError):
            AssetRegister().add("not-an-equipment")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
