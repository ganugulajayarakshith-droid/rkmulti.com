"""Tests for M02 Business Management — business_documents."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m02_business.business_documents import (
    BusinessDocument,
    BusinessDocumentRegistry,
)


class BusinessDocumentTests(unittest.TestCase):
    def test_days_to_expiry(self) -> None:
        doc = BusinessDocument("licence", "L-1", expiry_date="2026-12-31")
        self.assertEqual(doc.days_to_expiry(dt.date(2026, 12, 1)), 30)

    def test_is_expired(self) -> None:
        doc = BusinessDocument("licence", "L-1", expiry_date="2020-01-01")
        self.assertTrue(doc.is_expired(dt.date(2026, 1, 1)))

    def test_is_expiring_soon(self) -> None:
        doc = BusinessDocument("licence", "L-1", expiry_date="2026-12-31")
        self.assertTrue(doc.is_expiring_soon(days=30, now=dt.date(2026, 12, 15)))
        self.assertFalse(doc.is_expiring_soon(days=30, now=dt.date(2026, 1, 1)))

    def test_no_expiry(self) -> None:
        doc = BusinessDocument("licence", "L-1")
        self.assertIsNone(doc.days_to_expiry())
        self.assertFalse(doc.is_expired())

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(ValueError):
            BusinessDocument("nope", "1")

    def test_to_dict(self) -> None:
        doc = BusinessDocument("licence", "L-1", expiry_date="2026-12-31").to_dict()
        self.assertEqual(doc["expiry_date"], "2026-12-31")


class RegistryTests(unittest.TestCase):
    def test_add_get_remove(self) -> None:
        registry = BusinessDocumentRegistry()
        doc = BusinessDocument("licence", "L-1")
        registry.add(doc)
        self.assertIs(registry.get("licence"), doc)
        self.assertTrue(registry.remove("licence"))
        self.assertFalse(registry.remove("licence"))

    def test_expired_and_expiring(self) -> None:
        registry = BusinessDocumentRegistry()
        registry.add(BusinessDocument("licence", "L-1", expiry_date="2020-01-01"))
        registry.add(BusinessDocument("registration", "R-1", expiry_date="2026-12-31"))
        now = dt.date(2026, 12, 20)
        self.assertEqual(
            [d.document_number for d in registry.expired(now)], ["L-1"]
        )
        self.assertEqual(
            [d.document_number for d in registry.expiring_soon(days=30, now=now)],
            ["R-1"],
        )

    def test_len(self) -> None:
        registry = BusinessDocumentRegistry()
        registry.add(BusinessDocument("licence", "L-1"))
        self.assertEqual(len(registry), 1)


if __name__ == "__main__":
    unittest.main()
