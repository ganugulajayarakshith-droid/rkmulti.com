"""Tests for M01 Core Kernel — scheduler."""

from __future__ import annotations

import unittest

from core.scheduler import Scheduler


class SchedulerTests(unittest.TestCase):
    def test_one_shot_runs_once(self) -> None:
        scheduler = Scheduler()
        calls: list = []
        scheduler.schedule(lambda: calls.append(1) or 1, delay=10, now=0)
        self.assertEqual(scheduler.run_due(now=9), [])
        self.assertEqual(scheduler.run_due(now=10), [1])
        self.assertEqual(scheduler.run_due(now=11), [])
        self.assertEqual(calls, [1])

    def test_repeat_reschedules(self) -> None:
        scheduler = Scheduler()
        calls: list = []
        scheduler.schedule(lambda: calls.append(1), interval=5, now=0)
        scheduler.run_due(now=0)
        scheduler.run_due(now=4)
        scheduler.run_due(now=5)
        self.assertEqual(calls, [1, 1])

    def test_cancel(self) -> None:
        scheduler = Scheduler()
        calls: list = []
        job_id = scheduler.schedule(lambda: calls.append(1), delay=0, now=0)
        self.assertTrue(scheduler.cancel(job_id))
        self.assertEqual(scheduler.run_due(now=0), [])
        self.assertFalse(scheduler.cancel(job_id))

    def test_args_and_kwargs(self) -> None:
        scheduler = Scheduler()
        out: list = []
        scheduler.schedule(lambda a, b=0: out.append(a + b), args=(2,), kwargs={"b": 3}, now=0)
        scheduler.run_due(now=0)
        self.assertEqual(out, [5])

    def test_pending_count(self) -> None:
        scheduler = Scheduler()
        scheduler.schedule(lambda: None, delay=1, now=0)
        scheduler.schedule(lambda: None, delay=2, now=0)
        self.assertEqual(scheduler.pending(), 2)
        scheduler.run_due(now=1)
        self.assertEqual(scheduler.pending(), 1)

    def test_invalid_delay_raises(self) -> None:
        scheduler = Scheduler()
        with self.assertRaises(ValueError):
            scheduler.schedule(lambda: None, delay=-1)


if __name__ == "__main__":
    unittest.main()
