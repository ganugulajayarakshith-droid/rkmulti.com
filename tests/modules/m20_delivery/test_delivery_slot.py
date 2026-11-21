"""Tests for M20 Delivery — delivery_slot."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery_slot import DeliverySlot


class DeliverySlotTests(unittest.TestCase):
    def test_book(self) -> None:
        slot = DeliverySlot("s1")
        slot.book()
        self.assertEqual(slot.status, "booked")
        with self.assertRaises(ValueError):
            slot.book()


if __name__ == "__main__":
    unittest.main()
