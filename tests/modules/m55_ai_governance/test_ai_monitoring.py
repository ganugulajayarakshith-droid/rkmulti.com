"""Tests for M55 AI Governance — ai_monitoring."""

from __future__ import annotations

import unittest

from modules.m55_ai_governance.ai_monitoring import AiMonitoring


class AiMonitoringTests(unittest.TestCase):
    def test_healthy(self) -> None:
        monitor = AiMonitoring(latency_threshold_ms=1000, error_rate_threshold=0.1)
        monitor.record(500)
        monitor.record(600)
        self.assertTrue(monitor.is_healthy())

    def test_degraded_by_latency(self) -> None:
        monitor = AiMonitoring(latency_threshold_ms=1000, error_rate_threshold=0.1)
        monitor.record(2000)
        self.assertFalse(monitor.is_healthy())

    def test_negative_latency_raises(self) -> None:
        with self.assertRaises(ValueError):
            AiMonitoring().record(-1)


if __name__ == "__main__":
    unittest.main()
