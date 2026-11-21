"""Tests for M56 Nutrition — food_database."""

from __future__ import annotations

import unittest

from modules.m56_nutrition.food_database import FoodDatabase


class FoodDatabaseTests(unittest.TestCase):
    def test_add_get(self) -> None:
        db = FoodDatabase()
        db.add("rice", "Rice", "130", "2.7", "28", "0.3")
        self.assertEqual(db.get("rice")["name"], "Rice")
        self.assertEqual(len(db), 1)

    def test_unknown_raises(self) -> None:
        with self.assertRaises(KeyError):
            FoodDatabase().get("missing")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            FoodDatabase().add("rice", " ", "1", "1", "1", "1")


if __name__ == "__main__":
    unittest.main()
