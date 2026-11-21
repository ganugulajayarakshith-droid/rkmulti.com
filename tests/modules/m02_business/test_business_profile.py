"""Tests for M02 Business Management — business_profile."""

from __future__ import annotations

import unittest

from modules.m02_business.business_profile import BusinessProfile


class BusinessProfileTests(unittest.TestCase):
    def test_create_with_business_lines(self) -> None:
        profile = BusinessProfile("Rathna Krishna Farms", business_lines=["veg", "fruits"])
        self.assertEqual(profile.business_lines, ["veg", "fruits"])

    def test_add_business_line_normalizes(self) -> None:
        profile = BusinessProfile("X")
        self.assertEqual(profile.add_business_line("RO_WATER"), "ro_water")

    def test_add_duplicate_is_idempotent(self) -> None:
        profile = BusinessProfile("X")
        profile.add_business_line("veg")
        profile.add_business_line("veg")
        self.assertEqual(profile.business_lines, ["veg"])

    def test_remove_business_line(self) -> None:
        profile = BusinessProfile("X", business_lines=["veg", "fruits"])
        self.assertTrue(profile.remove_business_line("veg"))
        self.assertFalse(profile.remove_business_line("veg"))

    def test_is_multi_business(self) -> None:
        self.assertFalse(BusinessProfile("X", business_lines=["veg"]).is_multi_business)
        self.assertTrue(
            BusinessProfile("X", business_lines=["veg", "kirana"]).is_multi_business
        )

    def test_is_active(self) -> None:
        self.assertTrue(BusinessProfile("X").is_active)
        self.assertFalse(BusinessProfile("X", status="suspended").is_active)

    def test_invalid_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            BusinessProfile("  ")
        with self.assertRaises(ValueError):
            BusinessProfile("X", currency="INR1")
        with self.assertRaises(ValueError):
            BusinessProfile("X", business_lines=["nope"])

    def test_to_dict(self) -> None:
        data = BusinessProfile("X", business_lines=["veg"]).to_dict()
        self.assertEqual(data["business_lines"], ["veg"])


if __name__ == "__main__":
    unittest.main()
