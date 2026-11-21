"""Tests for M01 Core Kernel — cache."""

from __future__ import annotations

import time
import unittest

from core.cache import Cache


class CacheTests(unittest.TestCase):
    def test_set_get(self) -> None:
        cache = Cache()
        cache.set("a", 1)
        self.assertEqual(cache.get("a"), 1)
        self.assertTrue(cache.has("a"))

    def test_get_or_set_computes_once(self) -> None:
        cache = Cache()
        calls: list = []

        def factory():
            calls.append(1)
            return "v"

        self.assertEqual(cache.get_or_set("k", factory), "v")
        self.assertEqual(cache.get_or_set("k", factory), "v")
        self.assertEqual(len(calls), 1)

    def test_lru_eviction(self) -> None:
        cache = Cache(max_size=2)
        cache.set("a", 1)
        cache.set("b", 2)
        cache.set("c", 3)
        self.assertIsNone(cache.get("a"))
        self.assertEqual(cache.get("b"), 2)
        self.assertEqual(cache.stats()["evictions"], 1)

    def test_ttl_expiry(self) -> None:
        cache = Cache()
        cache.set("x", 1, ttl=0.01)
        time.sleep(0.05)
        self.assertIsNone(cache.get("x"))

    def test_delete_clear(self) -> None:
        cache = Cache()
        cache.set("a", 1)
        cache.set("b", 2)
        self.assertTrue(cache.delete("a"))
        self.assertFalse(cache.delete("a"))
        cache.clear()
        self.assertEqual(len(cache), 0)

    def test_negative_ttl_raises(self) -> None:
        cache = Cache()
        with self.assertRaises(ValueError):
            cache.set("a", 1, ttl=-1)


if __name__ == "__main__":
    unittest.main()
