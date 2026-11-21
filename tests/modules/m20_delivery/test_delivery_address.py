"""Tests for M20 Delivery — delivery_address."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery_address import DeliveryAddress


class DeliveryAddressTests(unittest.TestCase):
    def test_full_address(self) -> None:
        addr = DeliveryAddress("a1", "c1", "12 MG Road", city="Hyderabad", pincode="500001")
        self.assertEqual(addr.full_address, "12 MG Road, Hyderabad, 500001")

    def test_invalid_pincode_raises(self) -> None:
        with self.assertRaises(ValueError):
            DeliveryAddress("a1", "c1", "x", pincode="123")


if __name__ == "__main__":
    unittest.main()
