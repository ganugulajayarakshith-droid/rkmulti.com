"""Tests for M44 Reconciliation — mismatch_alert."""

from __future__ import annotations

import unittest

from modules.m44_reconciliation.mismatch_alert import MismatchAlert


class MismatchAlertTests(unittest.TestCase):
    def test_create(self) -> None:
        alert = MismatchAlert("reconciliation", "cash mismatch", severity="critical", reference="cash")
        self.assertEqual(alert.severity, "critical")

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            MismatchAlert("", "msg")
        with self.assertRaises(ValueError):
            MismatchAlert("type", "")
        with self.assertRaises(ValueError):
            MismatchAlert("type", "msg", severity="bogus")


if __name__ == "__main__":
    unittest.main()
