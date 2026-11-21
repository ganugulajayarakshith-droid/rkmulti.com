"""Tests for M01 Core Kernel — metrics."""

from __future__ import annotations

import unittest

from core.metrics import Metrics


class MetricsTests(unittest.TestCase):
    def test_increment_decrement(self) -> None:
        metrics = Metrics()
        metrics.increment("orders")
        metrics.increment("orders", 2)
        self.assertEqual(metrics.get_counter("orders"), 3)
        metrics.decrement("orders")
        self.assertEqual(metrics.get_counter("orders"), 2)

    def test_gauge(self) -> None:
        metrics = Metrics()
        metrics.gauge("temp", 36.5)
        self.assertEqual(metrics.get_gauge("temp"), 36.5)

    def test_observe_and_percentile(self) -> None:
        metrics = Metrics()
        for value in [1, 2, 3, 4, 5]:
            metrics.observe("lat", value)
        self.assertEqual(metrics.histogram_percentile("lat", 0.5), 3)

    def test_tags_separate_series(self) -> None:
        metrics = Metrics()
        metrics.increment("x", tags={"a": 1})
        metrics.increment("x", tags={"a": 2})
        self.assertEqual(metrics.get_counter("x", tags={"a": 1}), 1)
        self.assertEqual(metrics.get_counter("x", tags={"a": 2}), 1)

    def test_snapshot(self) -> None:
        metrics = Metrics()
        metrics.increment("x")
        self.assertEqual(metrics.snapshot()["counters"], {"x": 1})


if __name__ == "__main__":
    unittest.main()
