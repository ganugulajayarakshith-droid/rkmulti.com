"""Tests for M06 Search & Discovery — search_cache."""

from __future__ import annotations

import time
import unittest

from modules.m06_search.search_cache import SearchCache


class SearchCacheTests(unittest.TestCase):
    def test_set_and_get(self) -> None:
        cache = SearchCache()
        cache.set("a", 1)
        self.assertEqual(cache.get("a"), 1)
        self.assertTrue(cache.has("a"))

    def test_get_missing_returns_none(self) -> None:
        cache = SearchCache()
        self.assertIsNone(cache.get("missing"))
        self.assertFalse(cache.has("missing"))

    def test_lru_eviction(self) -> None:
        cache = SearchCache(max_size=2)
        cache.set("a", 1)
        cache.set("b", 2)
        cache.set("c", 3)
        self.assertIsNone(cache.get("a"))
        self.assertEqual(cache.get("b"), 2)
        self.assertEqual(cache.get("c"), 3)
        self.assertEqual(cache.stats()["evictions"], 1)

    def test_ttl_expiry(self) -> None:
        cache = SearchCache()
        cache.set("x", 99, ttl=0.01)
        time.sleep(0.05)
        self.assertIsNone(cache.get("x"))

    def test_ttl_zero_never_expires(self) -> None:
        cache = SearchCache()
        cache.set("x", 99, ttl=0)
        self.assertEqual(cache.get("x"), 99)

    def test_delete_and_clear(self) -> None:
        cache = SearchCache()
        cache.set("a", 1)
        cache.set("b", 2)
        self.assertTrue(cache.delete("a"))
        self.assertFalse(cache.delete("a"))
        cache.clear()
        self.assertEqual(len(cache), 0)

    def test_normalize_key(self) -> None:
        cache = SearchCache()
        key = cache.normalize_key(" Tomato ", {"b": 2, "a": 1})
        self.assertEqual(key, "tomato||[('a', 1), ('b', 2)]")

    def test_stats_counts_hits_and_misses(self) -> None:
        cache = SearchCache()
        cache.set("a", 1)
        cache.get("a")
        cache.get("a")
        cache.get("missing")
        stats = cache.stats()
        self.assertEqual(stats["hits"], 2)
        self.assertEqual(stats["misses"], 1)

    def test_negative_ttl_raises(self) -> None:
        cache = SearchCache()
        with self.assertRaises(ValueError):
            cache.set("a", 1, ttl=-1)


if __name__ == "__main__":
    unittest.main()
