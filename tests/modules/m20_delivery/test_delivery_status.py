"""Tests for M20 Delivery — delivery_status."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery_status import DeliveryStatus


class DeliveryStatusTests(unittest.TestCase):
    def test_parse(self) -> None:
        self.assertEqual(DeliveryStatus.parse("IN_TRANSIT"), DeliveryStatus.IN_TRANSIT)
        with self.assertRaises(ValueError):
            DeliveryStatus.parse("nope")


if __name__ == "__main__":
    unittest.main()
