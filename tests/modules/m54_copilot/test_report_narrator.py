"""Tests for M54 Copilot — report_narrator."""

from __future__ import annotations

import unittest

from modules.m54_copilot.report_narrator import ReportNarrator


class ReportNarratorTests(unittest.TestCase):
    def test_narrate(self) -> None:
        summary = {"total": "400", "average": "200", "best": "kirana", "worst": "veg"}
        narrative = ReportNarrator().narrate("Sales", summary)
        self.assertIn("Sales", narrative)
        self.assertIn("400", narrative)

    def test_empty_title_raises(self) -> None:
        with self.assertRaises(ValueError):
            ReportNarrator().narrate(" ", {})


if __name__ == "__main__":
    unittest.main()
