"""Tests for M01 Core Kernel — heartbeat."""

from __future__ import annotations

import unittest

from core.heartbeat import Heartbeat


class HeartbeatTests(unittest.TestCase):
    def test_beat_and_last(self) -> None:
        heartbeat = Heartbeat()
        heartbeat.beat("a", now=100)
        self.assertEqual(heartbeat.last_beat("a"), 100)

    def test_is_alive(self) -> None:
        heartbeat = Heartbeat()
        heartbeat.beat("a", now=100)
        self.assertTrue(heartbeat.is_alive("a", 10, now=105))
        self.assertFalse(heartbeat.is_alive("a", 10, now=111))
        self.assertFalse(heartbeat.is_alive("missing", 10, now=100))

    def test_stale(self) -> None:
        heartbeat = Heartbeat()
        heartbeat.beat("a", now=100)
        heartbeat.beat("b", now=120)
        self.assertEqual(heartbeat.stale(10, now=115), ["a"])

    def test_remove(self) -> None:
        heartbeat = Heartbeat()
        heartbeat.beat("a")
        self.assertTrue(heartbeat.remove("a"))
        self.assertFalse(heartbeat.remove("a"))


if __name__ == "__main__":
    unittest.main()
