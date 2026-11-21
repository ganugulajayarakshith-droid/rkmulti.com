"""Tests for M29 Telephony Integration — call_record."""

from __future__ import annotations

import unittest

from modules.m29_telephony.call_record import CallLog


class CallLogTests(unittest.TestCase):
    def test_record_and_latest(self) -> None:
        log = CallLog()
        log.record("inbound", "100", "200", duration_seconds="120")
        log.record("outbound", "200", "100", duration_seconds="30")
        self.assertEqual(log.latest("100").direction, "outbound")

    def test_calls_for(self) -> None:
        log = CallLog()
        log.record("inbound", "100", "200")
        log.record("inbound", "300", "400")
        self.assertEqual(len(log.calls_for("200")), 1)

    def test_invalid_direction_raises(self) -> None:
        log = CallLog()
        with self.assertRaises(ValueError):
            log.record("sideways", "100", "200")


if __name__ == "__main__":
    unittest.main()
