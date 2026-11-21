"""Tests for M46 Premises — premises."""

from __future__ import annotations

import unittest

from modules.m46_premises.premises import Premises


class PremisesTests(unittest.TestCase):
    def test_create(self) -> None:
        premises = Premises("Main Shop", "shop", area_sqft="1200")
        self.assertEqual(premises.premises_type, "shop")
        self.assertEqual(premises.to_dict()["area_sqft"], "1200")

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            Premises("X", "airport")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Premises(" ", "shop")


if __name__ == "__main__":
    unittest.main()
