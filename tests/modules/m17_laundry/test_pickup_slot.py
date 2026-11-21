"""Tests for M17 Laundry — pickup_slot."""

from __future__ import annotations

import unittest

from modules.m17_laundry.pickup_slot import PickupSlot


class PickupSlotTests(unittest.TestCase):
    def test_book(self) -> None:
        slot = PickupSlot("s1")
        slot.book()
        self.assertEqual(slot.status, "booked")
        with self.assertRaises(ValueError):
            slot.book()


if __name__ == "__main__":
    unittest.main()
