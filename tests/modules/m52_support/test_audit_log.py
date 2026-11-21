"""Tests for M52 Support — audit_log."""

from __future__ import annotations

import unittest

from modules.m52_support.audit_log import AuditLog


class AuditLogTests(unittest.TestCase):
    def test_record_and_query(self) -> None:
        log = AuditLog()
        log.record("owner", "price_change", "product:1", details={"old": "10"})
        log.record("owner", "price_change", "product:2")
        self.assertEqual(len(log), 2)
        self.assertEqual(len(log.for_entity("product:1")), 1)

    def test_empty_actor_raises(self) -> None:
        with self.assertRaises(ValueError):
            AuditLog().record(" ", "action", "entity")


if __name__ == "__main__":
    unittest.main()
