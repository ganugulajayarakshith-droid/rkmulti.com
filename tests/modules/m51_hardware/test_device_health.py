"""Tests for M51 Hardware — device_health."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m51_hardware.device_health import DeviceHealth


class DeviceHealthTests(unittest.TestCase):
    def test_healthy(self) -> None:
        health = DeviceHealth("s1", online=True, timeout_seconds=30)
        health.heartbeat()
        self.assertTrue(health.is_healthy())

    def test_offline_unhealthy(self) -> None:
        health = DeviceHealth("s1", online=False)
        self.assertFalse(health.is_healthy())

    def test_stale_heartbeat_unhealthy(self) -> None:
        health = DeviceHealth("s1", online=True, timeout_seconds=30)
        health.heartbeat()
        future = health.to_dict()["last_heartbeat"]
        reference = dt.datetime.fromisoformat(future) + dt.timedelta(seconds=60)
        self.assertFalse(health.is_healthy(reference))


if __name__ == "__main__":
    unittest.main()
