"""Tests for M01 Core Kernel — shutdown."""

from __future__ import annotations

import unittest

from core.shutdown import ShutdownManager


class ShutdownManagerTests(unittest.TestCase):
    def test_lifo_order(self) -> None:
        manager = ShutdownManager()
        order: list = []
        manager.register(lambda: order.append("a"), name="a")
        manager.register(lambda: order.append("b"), name="b")
        self.assertEqual(manager.shutdown(), ["b", "a"])

    def test_idempotent(self) -> None:
        manager = ShutdownManager()
        calls: list = []
        manager.register(lambda: calls.append(1), name="a")
        manager.shutdown()
        manager.shutdown()
        self.assertEqual(calls, [1])

    def test_register_after_shutdown_raises(self) -> None:
        manager = ShutdownManager()
        manager.shutdown()
        with self.assertRaises(RuntimeError):
            manager.register(lambda: None)

    def test_is_shutdown(self) -> None:
        manager = ShutdownManager()
        self.assertFalse(manager.is_shutdown())
        manager.shutdown()
        self.assertTrue(manager.is_shutdown())


if __name__ == "__main__":
    unittest.main()
