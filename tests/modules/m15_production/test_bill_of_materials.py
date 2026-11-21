"""Tests for M15 Production — bill_of_materials."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m15_production.bill_of_materials import BillOfMaterials


class BillOfMaterialsTests(unittest.TestCase):
    def test_components(self) -> None:
        bom = BillOfMaterials("p1", components={"tomato": "10"})
        bom.add_component("salt", "1")
        self.assertEqual(bom.components()["tomato"], Decimal("10"))
        self.assertEqual(len(bom), 2)

    def test_non_positive_raises(self) -> None:
        bom = BillOfMaterials("p1")
        with self.assertRaises(ValueError):
            bom.add_component("x", "0")


if __name__ == "__main__":
    unittest.main()
