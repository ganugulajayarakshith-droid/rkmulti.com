"""Tests for M52 Support — compliance_document."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m52_support.compliance_document import ComplianceDocument


class ComplianceDocumentTests(unittest.TestCase):
    def test_expiry(self) -> None:
        doc = ComplianceDocument("FSSAI Licence", "licence", expiry=dt.date(2024, 12, 31))
        self.assertTrue(doc.is_expired(dt.date(2025, 1, 1)))

    def test_archive(self) -> None:
        doc = ComplianceDocument("FSSAI Licence", "licence")
        doc.archive()
        self.assertEqual(doc.status, "archived")


if __name__ == "__main__":
    unittest.main()
