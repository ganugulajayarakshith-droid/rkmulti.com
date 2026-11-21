"""Tests for M50 Offline Sync — local_store."""

from __future__ import annotations

import unittest

from modules.m50_offline_sync.local_store import LocalStore


class LocalStoreTests(unittest.TestCase):
    def test_put_get(self) -> None:
        store = LocalStore()
        store.put("k1", "v1")
        self.assertEqual(store.value("k1"), "v1")
        self.assertEqual(store.get("k1")["revision"], 1)

    def test_delete(self) -> None:
        store = LocalStore()
        store.put("k1", "v1")
        store.delete("k1")
        self.assertEqual(len(store), 0)

    def test_unknown_delete_raises(self) -> None:
        with self.assertRaises(KeyError):
            LocalStore().delete("missing")

    def test_empty_key_raises(self) -> None:
        with self.assertRaises(ValueError):
            LocalStore().put("", "v")


if __name__ == "__main__":
    unittest.main()
