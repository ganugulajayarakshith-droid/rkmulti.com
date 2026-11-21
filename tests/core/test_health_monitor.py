"""Tests for M01 Core Kernel — health_monitor."""

from __future__ import annotations

import unittest

from core.health_monitor import HealthMonitor


def _boom() -> tuple:
    raise RuntimeError("down")


class HealthMonitorTests(unittest.TestCase):
    def test_all_ok(self) -> None:
        monitor = HealthMonitor()
        monitor.register("db", lambda: (True, "ok"))
        monitor.register("cache", lambda: (True, "ok"))
        status = monitor.check_all()
        self.assertEqual(status.status, "ok")
        self.assertTrue(status.is_healthy)

    def test_degraded(self) -> None:
        monitor = HealthMonitor()
        monitor.register("a", lambda: (True, "ok"))
        monitor.register("b", lambda: (False, "down"))
        self.assertEqual(monitor.check_all().status, "degraded")

    def test_unhealthy(self) -> None:
        monitor = HealthMonitor()
        monitor.register("a", lambda: (False, "down"))
        self.assertEqual(monitor.check_all().status, "unhealthy")

    def test_check_unknown_returns_none(self) -> None:
        monitor = HealthMonitor()
        self.assertIsNone(monitor.check("nope"))

    def test_exception_in_check_is_caught(self) -> None:
        monitor = HealthMonitor()
        monitor.register("a", _boom)
        status = monitor.check_all()
        self.assertFalse(status.checks["a"][0])

    def test_unregister(self) -> None:
        monitor = HealthMonitor()
        monitor.register("a", lambda: (True, ""))
        self.assertTrue(monitor.unregister("a"))
        self.assertFalse(monitor.unregister("a"))


if __name__ == "__main__":
    unittest.main()
