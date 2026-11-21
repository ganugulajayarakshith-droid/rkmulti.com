"""Tests for M30 WhatsApp Operations — whatsapp_delivery_status."""

from __future__ import annotations

import unittest

from modules.m30_whatsapp.whatsapp_delivery_status import WhatsAppDeliveryStatus


class WhatsAppDeliveryStatusTests(unittest.TestCase):
    def test_track(self) -> None:
        status = WhatsAppDeliveryStatus()
        status.track("m1", "delivered")
        self.assertTrue(status.is_delivered("m1"))
        self.assertFalse(status.is_read("m1"))
        status.track("m1", "read")
        self.assertTrue(status.is_read("m1"))

    def test_unknown(self) -> None:
        status = WhatsAppDeliveryStatus()
        self.assertIsNone(status.status_of("nope"))


if __name__ == "__main__":
    unittest.main()
