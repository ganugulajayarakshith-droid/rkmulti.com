"""Tests for M20 Delivery — delivery_eta."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m20_delivery.delivery_eta import DeliveryEta


class DeliveryEtaTests(unittest.TestCase):
    def test_arrival(self) -> None:
        eta = DeliveryEta("d1", estimated_minutes=30)
        start = dt.datetime(2026, 1, 1, 10, 0)
        self.assertEqual(eta.arrival_time(start), dt.datetime(2026, 1, 1, 10, 30))

    def test_is_late(self) -> None:
        eta = DeliveryEta("d1", estimated_minutes=30)
        self.assertTrue(eta.is_late(45))
        self.assertEqual(eta.delay_minutes(45), 15)


if __name__ == "__main__":
    unittest.main()
