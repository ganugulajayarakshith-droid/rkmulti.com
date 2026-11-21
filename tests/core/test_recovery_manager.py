"""Tests for M01 Core Kernel — recovery_manager."""

from __future__ import annotations

import unittest

from core.recovery_manager import CircuitBreaker, RecoveryManager


def _boom():
    raise ValueError("x")


class RecoveryManagerTests(unittest.TestCase):
    def test_execute_success(self) -> None:
        manager = RecoveryManager()
        self.assertEqual(manager.execute(lambda: 5, retries=2, backoff=0), 5)

    def test_execute_retries_then_succeeds(self) -> None:
        manager = RecoveryManager()
        calls: list = []

        def flaky():
            calls.append(1)
            if len(calls) < 3:
                raise ValueError("x")
            return "ok"

        self.assertEqual(manager.execute(flaky, retries=3, backoff=0), "ok")
        self.assertEqual(len(calls), 3)

    def test_execute_exhausts(self) -> None:
        manager = RecoveryManager()
        with self.assertRaises(ValueError):
            manager.execute(_boom, retries=2, backoff=0)
        self.assertEqual(manager.failures(), 3)

    def test_failures_reset(self) -> None:
        manager = RecoveryManager()
        with self.assertRaises(ValueError):
            manager.execute(_boom, retries=0, backoff=0)
        self.assertEqual(manager.failures(), 1)
        manager.reset()
        self.assertEqual(manager.failures(), 0)


class CircuitBreakerTests(unittest.TestCase):
    def test_closed_by_default(self) -> None:
        breaker = CircuitBreaker()
        self.assertEqual(breaker.state, CircuitBreaker.CLOSED)

    def test_opens_after_threshold(self) -> None:
        breaker = CircuitBreaker(failure_threshold=2)
        for _ in range(2):
            with self.assertRaises(ValueError):
                breaker.call(_boom)
        self.assertEqual(breaker.state, CircuitBreaker.OPEN)
        with self.assertRaises(RuntimeError):
            breaker.call(lambda: 1)

    def test_success_resets(self) -> None:
        breaker = CircuitBreaker(failure_threshold=2)
        with self.assertRaises(ValueError):
            breaker.call(_boom)
        breaker.call(lambda: 1)
        self.assertEqual(breaker.state, CircuitBreaker.CLOSED)


if __name__ == "__main__":
    unittest.main()
