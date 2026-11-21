"""Tests for M30 WhatsApp Operations — whatsapp_contact."""

from __future__ import annotations

import unittest

from modules.m30_whatsapp.whatsapp_contact import WhatsAppContact


class WhatsAppContactTests(unittest.TestCase):
    def test_can_message(self) -> None:
        self.assertTrue(WhatsAppContact("9876543210").can_message)
        self.assertFalse(WhatsAppContact("9876543210", opt_in=False).can_message)
        self.assertFalse(WhatsAppContact("9876543210", status="blocked").can_message)

    def test_empty_phone_raises(self) -> None:
        with self.assertRaises(ValueError):
            WhatsAppContact("  ")


if __name__ == "__main__":
    unittest.main()
