"""Tests for M52 Support — sla_escalation."""

from __future__ import annotations

import unittest

from modules.m52_support.sla_escalation import SlaEscalation


class SlaEscalationTests(unittest.TestCase):
    def test_breach(self) -> None:
        sla = SlaEscalation("high")
        self.assertEqual(sla.response_hours, 8)
        self.assertTrue(sla.is_breached(9))

    def test_escalate(self) -> None:
        sla = SlaEscalation("low")
        self.assertEqual(sla.escalate().severity, "medium")

    def test_critical_does_not_escalate(self) -> None:
        self.assertEqual(SlaEscalation("critical").escalate().severity, "critical")


if __name__ == "__main__":
    unittest.main()
