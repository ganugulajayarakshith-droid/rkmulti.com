"""Tests for M56 Nutrition — diet_preference."""

from __future__ import annotations

import unittest

from modules.m56_nutrition.diet_preference import DietPreference


class DietPreferenceTests(unittest.TestCase):
    def test_vegan_rejects_non_veg(self) -> None:
        pref = DietPreference(diet_type="vegan")
        self.assertFalse(pref.is_allowed(["non_veg"]))

    def test_allergy_rejected(self) -> None:
        pref = DietPreference(diet_type="veg", allergies=["peanuts"])
        self.assertFalse(pref.is_allowed(["peanuts"]))

    def test_allowed(self) -> None:
        pref = DietPreference(diet_type="veg", allergies=["peanuts"])
        self.assertTrue(pref.is_allowed(["veg"]))

    def test_invalid_diet_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            DietPreference(diet_type="keto")


if __name__ == "__main__":
    unittest.main()
