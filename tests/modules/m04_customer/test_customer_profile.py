"""Tests for M04 Customer Management — customer_profile."""

from __future__ import annotations

import unittest

from modules.m04_customer.customer_profile import CustomerProfile


class CustomerProfileTests(unittest.TestCase):
    def test_tags(self) -> None:
        profile = CustomerProfile("c1", tags=["VIP", "weekly"])
        self.assertTrue(profile.has_tag("vip"))
        self.assertTrue(profile.remove_tag("weekly"))
        self.assertFalse(profile.remove_tag("weekly"))

    def test_invalid_family_size_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerProfile("c1", family_size=0)

    def test_invalid_customer_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerProfile("  ")

    def test_to_dict(self) -> None:
        data = CustomerProfile("c1", family_size=4, tags=["vip"]).to_dict()
        self.assertEqual(data["family_size"], 4)
        self.assertEqual(data["tags"], ["vip"])


if __name__ == "__main__":
    unittest.main()
