"""Tests for M20 Delivery — delivery_confirmation."""

from __future__ import annotations

import unittest

from modules.m20_delivery.delivery import Delivery
from modules.m20_delivery.delivery_confirmation import DeliveryConfirmation


class DeliveryConfirmationTests(unittest.TestCase):
    def test_confirm(self) -> None:
        delivery = Delivery(None, "o1", "c1")
        record = DeliveryConfirmation().confirm(delivery, signature="signed")
        self.assertEqual(delivery.status, "delivered")
        self.assertEqual(record.signature, "signed")


if __name__ == "__main__":
    unittest.main()
