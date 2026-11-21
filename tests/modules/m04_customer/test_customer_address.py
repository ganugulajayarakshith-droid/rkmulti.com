"""Tests for M04 Customer Management — customer_address."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m04_customer.customer_address import CustomerAddress


class CustomerAddressTests(unittest.TestCase):
    def test_create_and_full_address(self) -> None:
        addr = CustomerAddress("a1", "c1", "12 MG Road", city="Hyderabad", pincode="500001")
        self.assertEqual(addr.full_address, "12 MG Road, Hyderabad, 500001")

    def test_coordinates_as_decimal(self) -> None:
        addr = CustomerAddress("a1", "c1", "x", latitude="17.385", longitude="78.4867")
        self.assertEqual(addr.latitude, Decimal("17.385"))

    def test_invalid_pincode_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerAddress("a1", "c1", "x", pincode="123")

    def test_invalid_line1_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerAddress("a1", "c1", "  ")

    def test_to_dict(self) -> None:
        data = CustomerAddress("a1", "c1", "x", is_default=True).to_dict()
        self.assertTrue(data["is_default"])


if __name__ == "__main__":
    unittest.main()
