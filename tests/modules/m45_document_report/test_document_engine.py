"""Tests for M45 Document — document_engine."""

from __future__ import annotations

import unittest

from modules.m45_document_report.document_engine import DocumentEngine


class DocumentEngineTests(unittest.TestCase):
    def test_generate(self) -> None:
        engine = DocumentEngine()
        result = engine.generate("Bill for {{ name }}", {"name": "Ravi"}, title="Invoice")
        self.assertEqual(result["rendered"], "Bill for Ravi")
        self.assertIn("document_id", result)
        self.assertEqual(result["page_count"], 1)

    def test_get(self) -> None:
        engine = DocumentEngine()
        result = engine.generate("Hello {{ x }}", {"x": "world"})
        self.assertEqual(engine.get(result["document_id"])["content"], "Hello world")

    def test_empty_template_raises(self) -> None:
        with self.assertRaises(ValueError):
            DocumentEngine().generate(" ", {})


if __name__ == "__main__":
    unittest.main()
