"""Tests for M48 Alert — alert_priority."""

from __future__ import annotations

import unittest

from modules.m48_alert.alert_priority import AlertPriority


class AlertPriorityTests(unittest.TestCase):
    def test_rank(self) -> None:
        self.assertTrue(AlertPriority("critical") > AlertPriority("low"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            AlertPriority("urgent")

    def test_is_valid(self) -> None:
        self.assertTrue(AlertPriority.is_valid("high"))
        self.assertFalse(AlertPriority.is_valid("urgent"))


if __name__ == "__main__":
    unittest.main()
