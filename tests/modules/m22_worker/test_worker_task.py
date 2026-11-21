"""Tests for M22 Worker — worker_task."""

from __future__ import annotations

import unittest

from modules.m22_worker.worker_task import WorkerTask


class WorkerTaskTests(unittest.TestCase):
    def test_status(self) -> None:
        task = WorkerTask(None, "e1", "Stack shelves")
        task.set_status("completed")
        self.assertEqual(task.status, "completed")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            WorkerTask(None, "e1", "x", status="nope")


if __name__ == "__main__":
    unittest.main()
