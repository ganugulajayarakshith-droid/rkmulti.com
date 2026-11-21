"""Tests for M45 Document — report_builder."""

from __future__ import annotations

import unittest

from modules.m45_document_report.report_builder import ReportBuilder


class ReportBuilderTests(unittest.TestCase):
    def test_build_with_totals(self) -> None:
        report = ReportBuilder().build("Sales", ["item", "amount"], [["tomato", "100"], ["onion", "50"]])
        self.assertEqual(report["row_count"], 2)
        self.assertEqual(report["totals"], [None, "150"])

    def test_width_mismatch_raises(self) -> None:
        with self.assertRaises(ValueError):
            ReportBuilder().build("Sales", ["a", "b"], [["1"]])

    def test_empty_headers_raises(self) -> None:
        with self.assertRaises(ValueError):
            ReportBuilder().build("Sales", [], [])


if __name__ == "__main__":
    unittest.main()
