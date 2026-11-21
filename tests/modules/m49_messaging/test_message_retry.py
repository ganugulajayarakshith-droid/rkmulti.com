"""Tests for M49 Messaging — message_retry."""

from __future__ import annotations

import unittest

from modules.m49_messaging.message_retry import MessageRetry


class MessageRetryTests(unittest.TestCase):
    def test_retry_eligibility(self) -> None:
        retry = MessageRetry(max_attempts=3, backoff_seconds=60)
        retry.record_failure("m1")
        self.assertTrue(retry.should_retry("m1"))
        self.assertEqual(retry.next_delay("m1"), 60)

    def test_exhausted(self) -> None:
        retry = MessageRetry(max_attempts=2, backoff_seconds=30)
        retry.record_failure("m1")
        retry.record_failure("m1")
        self.assertFalse(retry.should_retry("m1"))

    def test_reset(self) -> None:
        retry = MessageRetry(max_attempts=3)
        retry.record_failure("m1")
        retry.reset("m1")
        self.assertEqual(retry.attempts("m1"), 0)


if __name__ == "__main__":
    unittest.main()
