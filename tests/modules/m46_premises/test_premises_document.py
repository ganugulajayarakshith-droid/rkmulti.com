"""Tests for M46 Premises — premises_document."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m46_premises.premises_document import PremisesDocument


class PremisesDocumentTests(unittest.TestCase):
    def test_expiry(self) -> None:
        doc = PremisesDocument("p1", "Lease", "agreement", expiry_date=dt.date(2024, 12, 31))
        self.assertTrue(doc.is_expired(dt.date(2025, 1, 1)))
        self.assertEqual(doc.days_to_expiry(dt.date(2024, 12, 1)), 30)

    def test_no_expiry(self) -> None:
        doc = PremisesDocument("p1", "Lease", "agreement")
        self.assertFalse(doc.is_expired(dt.date(2030, 1, 1)))
        self.assertIsNone(doc.days_to_expiry(dt.date(2024, 1, 1)))

    def test_empty_title_raises(self) -> None:
        with self.assertRaises(ValueError):
            PremisesDocument("p1", " ", "agreement")


if __name__ == "__main__":
    unittest.main()
