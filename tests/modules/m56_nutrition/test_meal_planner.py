"""Tests for M56 Nutrition — meal_planner."""

from __future__ import annotations

import unittest

from modules.m56_nutrition.food_database import FoodDatabase
from modules.m56_nutrition.meal_planner import MealPlanner


class MealPlannerTests(unittest.TestCase):
    def test_plan_distributes_calories(self) -> None:
        db = FoodDatabase()
        db.add("rice", "Rice", "130", "2.7", "28", "0.3")
        db.add("dal", "Dal", "100", "7", "15", "1")
        planner = MealPlanner(db)
        plan = planner.plan("400", ["rice", "dal"])
        self.assertEqual(len(plan["items"]), 2)
        self.assertEqual(plan["items"][0]["calories"], "200")

    def test_empty_food_ids_raises(self) -> None:
        db = FoodDatabase()
        with self.assertRaises(ValueError):
            MealPlanner(db).plan("400", [])


if __name__ == "__main__":
    unittest.main()
