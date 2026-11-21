"""Tests for M45 Document — document_store."""

from __future__ import annotations

import unittest

from modules.m45_document_report.document_store import DocumentStore


class DocumentStoreTests(unittest.TestCase):
    def test_put_and_get(self) -> None:
        store = DocumentStore()
        record = store.put("content", title="Invoice #1", category="billing")
        self.assertEqual(store.get(record["document_id"])["title"], "Invoice #1")
        self.assertEqual(len(store), 1)

    def test_remove(self) -> None:
        store = DocumentStore()
        record = store.put("content", title="Invoice #1")
        store.remove(record["document_id"])
        self.assertEqual(len(store), 0)

    def test_unknown_raises(self) -> None:
        store = DocumentStore()
        with self.assertRaises(KeyError):
            store.get("missing")

    def test_empty_title_raises(self) -> None:
        with self.assertRaises(ValueError):
            DocumentStore().put("x", title=" ")


if __name__ == "__main__":
    unittest.main()
