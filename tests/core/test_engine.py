"""Tests for M01 Core Kernel — engine."""

from __future__ import annotations

import unittest

from core.engine import Engine, EngineError


class EngineTests(unittest.TestCase):
    def test_start_stop_ordering(self) -> None:
        engine = Engine()
        order: list = []
        engine.register(
            "a",
            start=lambda: order.append("a.start"),
            stop=lambda: order.append("a.stop"),
            order=2,
        )
        engine.register(
            "b",
            start=lambda: order.append("b.start"),
            stop=lambda: order.append("b.stop"),
            order=1,
        )
        engine.start()
        self.assertEqual(order, ["b.start", "a.start"])
        engine.stop()
        self.assertEqual(order, ["b.start", "a.start", "a.stop", "b.stop"])

    def test_start_is_idempotent(self) -> None:
        engine = Engine()
        calls: list = []
        engine.register("a", start=lambda: calls.append(1))
        engine.start()
        engine.start()
        self.assertEqual(calls, [1])

    def test_duplicate_register_raises(self) -> None:
        engine = Engine()
        engine.register("a")
        with self.assertRaises(EngineError):
            engine.register("a")

    def test_stop_skips_unstarted_components(self) -> None:
        engine = Engine()
        calls: list = []
        engine.register("a", stop=lambda: calls.append("stop"))
        engine.stop()
        self.assertEqual(calls, [])

    def test_state_transitions(self) -> None:
        engine = Engine()
        self.assertEqual(engine.state, "new")
        engine.start()
        self.assertTrue(engine.is_running())
        engine.stop()
        self.assertEqual(engine.state, "stopped")

    def test_component_names(self) -> None:
        engine = Engine()
        engine.register("a")
        engine.register("b")
        self.assertEqual(engine.component_names(), ["a", "b"])


if __name__ == "__main__":
    unittest.main()
