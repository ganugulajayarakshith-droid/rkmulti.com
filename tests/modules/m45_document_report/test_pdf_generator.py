"""Tests for M45 Document — pdf_generator."""

from __future__ import annotations

import unittest

from modules.m45_document_report.pdf_generator import PdfGenerator


class PdfGeneratorTests(unittest.TestCase):
    def test_generate(self) -> None:
        pdf = PdfGenerator(page_chars=10)
        result = pdf.generate(title="Invoice", content="A" * 25)
        self.assertEqual(result["title"], "Invoice")
        self.assertEqual(result["size_bytes"], 25)
        self.assertEqual(result["page_count"], 3)
        self.assertEqual(len(result["digest"]), 64)

    def test_empty_title_raises(self) -> None:
        with self.assertRaises(ValueError):
            PdfGenerator().generate(title=" ", content="x")

    def test_invalid_page_chars_raises(self) -> None:
        with self.assertRaises(ValueError):
            PdfGenerator(page_chars=0)


if __name__ == "__main__":
    unittest.main()
