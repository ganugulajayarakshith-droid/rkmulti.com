"""Tests for M20 Delivery — delivery_tracking."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery_tracking import DeliveryTracking


class DeliveryTrackingTests(unittest.TestCase):
    def test_record_and_latest(self) -> None:
        tracking = DeliveryTracking()
        tracking.record("d1", "assigned", "warehouse")
        tracking.record("d1", "delivered", "customer")
        self.assertEqual(tracking.latest("d1").status, "delivered")

    def test_empty_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            DeliveryTracking().record("  ", "x")


if __name__ == "__main__":
    unittest.main()
