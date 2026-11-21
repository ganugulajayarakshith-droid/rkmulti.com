"""Tests for M48 Alert — staff_alert."""

from __future__ import annotations

import unittest

from modules.m48_alert.staff_alert import StaffAlert


class StaffAlertTests(unittest.TestCase):
    def test_lifecycle(self) -> None:
        alert = StaffAlert("st1", "New order")
        alert.mark_sent()
        alert.acknowledge()
        self.assertEqual(alert.status, "acknowledged")

    def test_empty_staff_raises(self) -> None:
        with self.assertRaises(ValueError):
            StaffAlert(" ", "New order")


if __name__ == "__main__":
    unittest.main()
