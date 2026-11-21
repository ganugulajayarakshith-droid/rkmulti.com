"""Tests for M22 Worker — worker_performance."""

from __future__ import annotations

import unittest

from modules.m22_worker.worker_performance import WorkerPerformance


class WorkerPerformanceTests(unittest.TestCase):
    def test_tasks_and_rating(self) -> None:
        perf = WorkerPerformance("e1")
        perf.record_task_completed()
        perf.record_task_completed()
        perf.set_rating(4.5)
        self.assertEqual(perf.tasks_completed, 2)
        self.assertEqual(perf.rating, 4.5)

    def test_invalid_rating_raises(self) -> None:
        with self.assertRaises(ValueError):
            WorkerPerformance("e1").set_rating(9)


if __name__ == "__main__":
    unittest.main()
