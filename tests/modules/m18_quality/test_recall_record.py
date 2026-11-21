"""Tests for M18 Quality — recall_record."""

from __future__ import annotations

import unittest

from modules.m18_quality.recall_record import RecallRecord


class RecallRecordTests(unittest.TestCase):
    def test_close(self) -> None:
        record = RecallRecord("r1", "b1", "contamination")
        record.close()
        self.assertEqual(record.status, "closed")

    def test_invalid_status_raises(self) -> None:
        with self.assertRaises(ValueError):
            RecallRecord("r1", "b1", "x", status="nope")


if __name__ == "__main__":
    unittest.main()
