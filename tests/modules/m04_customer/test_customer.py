"""Tests for M04 Customer Management — customer."""

from __future__ import annotations

import unittest

from modules.m04_customer.customer import Customer


class CustomerTests(unittest.TestCase):
    def test_create(self) -> None:
        customer = Customer("c1", "Ravi", segment="hotel")
        self.assertEqual(customer.segment, "hotel")
        self.assertTrue(customer.is_active)

    def test_generated_id_when_missing(self) -> None:
        customer = Customer(None, "Ravi")
        self.assertTrue(customer.customer_id)

    def test_invalid_segment_raises(self) -> None:
        with self.assertRaises(ValueError):
            Customer("c1", "Ravi", segment="nope")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            Customer("c1", "Ravi", status="nope")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Customer("c1", "  ")

    def test_to_dict(self) -> None:
        data = Customer("c1", "Ravi", phone="9876543210").to_dict()
        self.assertEqual(data["phone"], "9876543210")


if __name__ == "__main__":
    unittest.main()
