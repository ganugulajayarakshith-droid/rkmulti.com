"""Tests for M56 Nutrition — nutrition_profile."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m56_nutrition.nutrition_profile import NutritionProfile


class NutritionProfileTests(unittest.TestCase):
    def test_bmr_male(self) -> None:
        profile = NutritionProfile("Ravi", "30", "70", "175", sex="male")
        self.assertEqual(profile.bmr(), Decimal("1648.75"))

    def test_tdee(self) -> None:
        profile = NutritionProfile("Ravi", "30", "70", "175", sex="male", activity="moderate")
        self.assertEqual(profile.tdee(), profile.bmr() * Decimal("1.55"))

    def test_invalid_sex_raises(self) -> None:
        with self.assertRaises(ValueError):
            NutritionProfile("Ravi", "30", "70", "175", sex="other")


if __name__ == "__main__":
    unittest.main()
