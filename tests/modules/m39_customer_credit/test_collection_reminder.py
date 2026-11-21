"""Tests for M39 Customer Credit — collection_reminder."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m39_customer_credit.collection_reminder import CollectionReminder


class CollectionReminderTests(unittest.TestCase):
    def test_lifecycle_and_overdue(self) -> None:
        reminder = CollectionReminder("c1", "500", dt.date(2024, 1, 10))
        self.assertTrue(reminder.is_overdue(dt.date(2024, 1, 11)))
        reminder.mark_sent(dt.date(2024, 1, 11))
        self.assertEqual(reminder.status, "sent")
        reminder.mark_paid()
        self.assertFalse(reminder.is_overdue(dt.date(2024, 1, 12)))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            CollectionReminder("", "100", dt.date(2024, 1, 1))
        with self.assertRaises(ValueError):
            CollectionReminder("c1", "0", dt.date(2024, 1, 1))


if __name__ == "__main__":
    unittest.main()
