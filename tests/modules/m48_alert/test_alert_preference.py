"""Tests for M48 Alert — alert_preference."""

from __future__ import annotations

import unittest

from modules.m48_alert.alert_preference import AlertPreference


class AlertPreferenceTests(unittest.TestCase):
    def test_enable_disable(self) -> None:
        pref = AlertPreference("c1", ["push", "whatsapp"])
        self.assertTrue(pref.is_enabled("push"))
        pref.disable("push")
        self.assertFalse(pref.is_enabled("push"))
        self.assertEqual(len(pref), 1)

    def test_invalid_channel_raises(self) -> None:
        with self.assertRaises(ValueError):
            AlertPreference("c1").enable("telegram")


if __name__ == "__main__":
    unittest.main()
