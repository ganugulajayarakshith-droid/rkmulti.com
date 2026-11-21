"""Tests for M04 Customer Management — customer_history."""

from __future__ import annotations

import unittest

from modules.m04_customer.customer_history import CustomerHistory


class CustomerHistoryTests(unittest.TestCase):
    def test_record_and_recent(self) -> None:
        history = CustomerHistory("c1")
        history.record("order", "ordered tomato")
        history.record("support", "called")
        self.assertEqual([e.event_type for e in history.recent()], ["support", "order"])

    def test_events_by_type(self) -> None:
        history = CustomerHistory("c1")
        history.record("order", "a")
        history.record("order", "b")
        history.record("support", "c")
        self.assertEqual(len(history.events_by_type("order")), 2)

    def test_empty_event_type_raises(self) -> None:
        history = CustomerHistory("c1")
        with self.assertRaises(ValueError):
            history.record("  ", "x")

    def test_invalid_customer_id_raises(self) -> None:
        with self.assertRaises(ValueError):
            CustomerHistory("  ")


if __name__ == "__main__":
    unittest.main()
