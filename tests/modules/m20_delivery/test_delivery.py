"""Tests for M20 Delivery — delivery."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery import Delivery


class DeliveryTests(unittest.TestCase):
    def test_create_and_status(self) -> None:
        delivery = Delivery(None, "o1", "c1")
        delivery.set_status("assigned")
        self.assertEqual(delivery.status, "assigned")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            Delivery(None, "o1", "c1", status="nope")


if __name__ == "__main__":
    unittest.main()
