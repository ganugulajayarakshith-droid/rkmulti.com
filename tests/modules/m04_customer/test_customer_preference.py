"""Tests for M04 Customer Management — customer_preference."""

from __future__ import annotations

import unittest

from modules.m04_customer.customer_preference import CustomerPreference


class CustomerPreferenceTests(unittest.TestCase):
    def test_defaults(self) -> None:
        pref = CustomerPreference("c1")
        self.assertEqual(pref.communication_channel, "whatsapp")
        self.assertFalse(pref.notify_promotions)

    def test_invalid_channel_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerPreference("c1", communication_channel="email")

    def test_invalid_customer_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerPreference("  ")

    def test_to_dict(self) -> None:
        data = CustomerPreference("c1", dietary_preferences=["veg"]).to_dict()
        self.assertEqual(data["dietary_preferences"], ["veg"])


if __name__ == "__main__":
    unittest.main()
