"""Tests for M56 Nutrition — nutrition_calculator."""

from __future__ import annotations

import unittest

from modules.m56_nutrition.food_database import FoodDatabase
from modules.m56_nutrition.nutrition_calculator import NutritionCalculator


class NutritionCalculatorTests(unittest.TestCase):
    def test_calculate(self) -> None:
        db = FoodDatabase()
        db.add("rice", "Rice", "130", "2.7", "28", "0.3")
        calculator = NutritionCalculator(db)
        result = calculator.calculate([{"food_id": "rice", "grams": "200"}])
        self.assertEqual(result["calories"], "260")
        self.assertEqual(result["protein_g"], "5.4")

    def test_negative_grams_raises(self) -> None:
        db = FoodDatabase()
        db.add("rice", "Rice", "130", "2.7", "28", "0.3")
        with self.assertRaises(ValueError):
            NutritionCalculator(db).calculate([{"food_id": "rice", "grams": "-1"}])


if __name__ == "__main__":
    unittest.main()
