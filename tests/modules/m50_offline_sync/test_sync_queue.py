"""Tests for M50 Offline Sync — sync_queue."""

from __future__ import annotations

import unittest

from modules.m50_offline_sync.sync_queue import SyncQueue


class SyncQueueTests(unittest.TestCase):
    def test_fifo(self) -> None:
        queue = SyncQueue()
        queue.enqueue("put", "k1", "v1")
        queue.enqueue("delete", "k2")
        self.assertEqual(queue.dequeue()["operation"], "put")
        self.assertEqual(queue.dequeue()["operation"], "delete")

    def test_invalid_operation_raises(self) -> None:
        with self.assertRaises(ValueError):
            SyncQueue().enqueue("update", "k1")


if __name__ == "__main__":
    unittest.main()
