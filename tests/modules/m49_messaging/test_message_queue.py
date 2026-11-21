"""Tests for M49 Messaging — message_queue."""

from __future__ import annotations

import unittest

from modules.m49_messaging.message_queue import MessageQueue


class MessageQueueTests(unittest.TestCase):
    def test_fifo(self) -> None:
        queue = MessageQueue()
        queue.enqueue({"id": "1"})
        queue.enqueue({"id": "2"})
        self.assertEqual(queue.dequeue()["id"], "1")
        self.assertEqual(queue.dequeue()["id"], "2")
        self.assertIsNone(queue.dequeue())

    def test_peek(self) -> None:
        queue = MessageQueue()
        queue.enqueue({"id": "1"})
        self.assertEqual(queue.peek()["id"], "1")
        self.assertEqual(len(queue), 1)

    def test_wrong_type_raises(self) -> None:
        with self.assertRaises(TypeError):
            MessageQueue().enqueue("not-a-dict")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
