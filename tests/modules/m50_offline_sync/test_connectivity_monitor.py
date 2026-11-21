"""Tests for M50 Offline Sync — connectivity_monitor."""

from __future__ import annotations

import unittest

from modules.m50_offline_sync.connectivity_monitor import ConnectivityMonitor


class ConnectivityMonitorTests(unittest.TestCase):
    def test_transition(self) -> None:
        monitor = ConnectivityMonitor(online=True)
        self.assertTrue(monitor.is_online())
        monitor.set_online(False)
        self.assertFalse(monitor.is_online())
        self.assertEqual(len(monitor), 2)

    def test_no_duplicate_transition(self) -> None:
        monitor = ConnectivityMonitor(online=True)
        monitor.set_online(True)
        self.assertEqual(len(monitor), 1)


if __name__ == "__main__":
    unittest.main()
