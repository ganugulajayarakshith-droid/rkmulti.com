"""Tests for M06 Search & Discovery — search_history."""

from __future__ import annotations

import unittest

from modules.m06_search.search_history import SearchHistory


class SearchHistoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.history = SearchHistory()
        self.history.record("tomato", user_id="u1", results_count=5)
        self.history.record("potato", user_id="u1", results_count=3)
        self.history.record("tomato", user_id="u2", results_count=2)
        self.history.record("tomato", results_count=0)

    def test_popular_queries(self) -> None:
        self.assertEqual(
            self.history.popular(), [("tomato", 3), ("potato", 1)]
        )

    def test_recent_for_user_is_reverse_chronological(self) -> None:
        recent = self.history.recent("u1", limit=10)
        self.assertEqual([e.query for e in recent], ["potato", "tomato"])

    def test_recent_global(self) -> None:
        self.assertEqual(len(self.history.recent(limit=10)), 4)

    def test_clear_user(self) -> None:
        removed = self.history.clear("u1")
        self.assertEqual(removed, 2)
        self.assertEqual(len(self.history), 2)
        self.assertEqual(self.history.recent("u1"), [])

    def test_clear_all(self) -> None:
        removed = self.history.clear()
        self.assertEqual(removed, 4)
        self.assertEqual(len(self.history), 0)

    def test_suggest_from_history(self) -> None:
        self.assertEqual(self.history.suggest_from_history("tom"), ["tomato"])

    def test_empty_query_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.history.record("   ")

    def test_results_count_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.history.record("tomato", results_count=-1)


if __name__ == "__main__":
    unittest.main()
