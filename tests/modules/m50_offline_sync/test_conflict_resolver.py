"""Tests for M50 Offline Sync — conflict_resolver."""

from __future__ import annotations

import unittest

from modules.m50_offline_sync.conflict_resolver import ConflictResolver


class ConflictResolverTests(unittest.TestCase):
    def test_local_wins_when_newer(self) -> None:
        resolver = ConflictResolver()
        local = {"value": "local", "updated_at": "2024-01-02T00:00:00+00:00"}
        remote = {"value": "remote", "updated_at": "2024-01-01T00:00:00+00:00"}
        self.assertEqual(resolver.resolve("k", local, remote)["value"], "local")

    def test_remote_wins_when_newer(self) -> None:
        resolver = ConflictResolver()
        local = {"value": "local", "updated_at": "2024-01-01T00:00:00+00:00"}
        remote = {"value": "remote", "updated_at": "2024-01-02T00:00:00+00:00"}
        self.assertEqual(resolver.resolve("k", local, remote)["value"], "remote")


if __name__ == "__main__":
    unittest.main()
