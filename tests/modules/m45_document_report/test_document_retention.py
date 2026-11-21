"""Tests for M45 Document — document_retention."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m45_document_report.document_retention import DEFAULT_RETENTION_DAYS, DocumentRetention


class DocumentRetentionTests(unittest.TestCase):
    def test_default_retention(self) -> None:
        retention = DocumentRetention()
        created = dt.date(2024, 1, 1)
        self.assertEqual(retention.retention_days("general"), DEFAULT_RETENTION_DAYS)
        self.assertTrue(retention.is_due(created, created + dt.timedelta(days=DEFAULT_RETENTION_DAYS)))

    def test_category_policy(self) -> None:
        retention = DocumentRetention({"tax": 30})
        created = dt.date(2024, 1, 1)
        self.assertTrue(retention.is_due(created, dt.date(2024, 2, 1), "tax"))
        self.assertFalse(retention.is_due(created, dt.date(2024, 1, 15), "tax"))

    def test_invalid_policy_raises(self) -> None:
        with self.assertRaises(ValueError):
            DocumentRetention({"tax": 0})

    def test_today_before_created_raises(self) -> None:
        with self.assertRaises(ValueError):
            DocumentRetention().is_due(dt.date(2024, 2, 1), dt.date(2024, 1, 1))


if __name__ == "__main__":
    unittest.main()
