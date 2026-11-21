"""Tests for M29 Telephony Integration — telephony_provider."""

from __future__ import annotations

import unittest

from modules.m29_telephony.telephony_provider import TelephonyProvider


class TelephonyProviderTests(unittest.TestCase):
    def test_dial_answer_hangup(self) -> None:
        provider = TelephonyProvider()
        call_id = provider.dial("100", "200")
        self.assertEqual(provider.state_of(call_id), "dialing")
        self.assertTrue(provider.answer(call_id))
        self.assertTrue(provider.hangup(call_id))
        self.assertEqual(provider.state_of(call_id), "ended")

    def test_unknown_call(self) -> None:
        provider = TelephonyProvider()
        self.assertFalse(provider.answer("nope"))

    def test_empty_numbers_raise(self) -> None:
        with self.assertRaises(ValueError):
            TelephonyProvider().dial("", "200")


if __name__ == "__main__":
    unittest.main()
