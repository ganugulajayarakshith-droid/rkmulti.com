"""Tests for M65 Restaurant — restaurant."""

from __future__ import annotations

import unittest

from modules.m65_restaurant.restaurant import Restaurant


class RestaurantTests(unittest.TestCase):
    def test_to_dict(self) -> None:
        restaurant = Restaurant("r1", "Saffron", area="Jubilee Hills", is_open=True, prep_time_mins=20)
        self.assertEqual(
            restaurant.to_dict(),
            {
                "restaurant_id": "r1",
                "name": "Saffron",
                "area": "Jubilee Hills",
                "is_open": True,
                "prep_time_mins": 20,
            },
        )

    def test_empty_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            Restaurant("  ", "Saffron")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Restaurant("r1", "  ")

    def test_negative_prep_time_raises(self) -> None:
        with self.assertRaises(ValueError):
            Restaurant("r1", "Saffron", prep_time_mins=-1)


if __name__ == "__main__":
    unittest.main()
