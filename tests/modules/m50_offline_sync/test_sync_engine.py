"""Tests for M50 Offline Sync — sync_engine."""

from __future__ import annotations

import unittest

from modules.m50_offline_sync.local_store import LocalStore
from modules.m50_offline_sync.sync_engine import SyncEngine


class SyncEngineTests(unittest.TestCase):
    def test_push(self) -> None:
        store = LocalStore()
        store.put("k1", "v1")
        engine = SyncEngine(store)
        remote: dict = {}
        self.assertEqual(engine.push(remote), 1)
        self.assertEqual(remote["k1"]["value"], "v1")

    def test_pull(self) -> None:
        store = LocalStore()
        engine = SyncEngine(store)
        remote = {"k1": {"value": "v1", "updated_at": "2024-01-01T00:00:00+00:00"}}
        self.assertEqual(engine.pull(remote), 1)
        self.assertEqual(store.value("k1"), "v1")

    def test_wrong_type_raises(self) -> None:
        with self.assertRaises(TypeError):
            SyncEngine("not-a-store")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
