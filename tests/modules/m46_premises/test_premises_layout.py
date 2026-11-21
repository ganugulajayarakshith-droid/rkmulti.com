"""Tests for M46 Premises — premises_layout."""

from __future__ import annotations

import unittest

from modules.m46_premises.premises import Premises
from modules.m46_premises.premises_layout import PremisesLayout


class PremisesLayoutTests(unittest.TestCase):
    def test_add_zone(self) -> None:
        layout = PremisesLayout(Premises("Shop", "shop", area_sqft="1000"))
        layout.add_zone("front", "600")
        layout.add_zone("back", "400")
        self.assertEqual(layout.free_area, 0)
        self.assertEqual(len(layout), 2)

    def test_exceeds_area_raises(self) -> None:
        layout = PremisesLayout(Premises("Shop", "shop", area_sqft="1000"))
        with self.assertRaises(ValueError):
            layout.add_zone("front", "1001")

    def test_negative_area_raises(self) -> None:
        layout = PremisesLayout(Premises("Shop", "shop", area_sqft="1000"))
        with self.assertRaises(ValueError):
            layout.add_zone("front", "-5")


if __name__ == "__main__":
    unittest.main()
