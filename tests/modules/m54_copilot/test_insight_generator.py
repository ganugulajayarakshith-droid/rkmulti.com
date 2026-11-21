"""Tests for M54 Copilot — insight_generator."""

from __future__ import annotations

import unittest

from modules.m54_copilot.insight_generator import InsightGenerator


class InsightGeneratorTests(unittest.TestCase):
    def test_generate(self) -> None:
        summary = InsightGenerator().generate({"veg": "100", "kirana": "300"})
        self.assertEqual(summary["count"], 2)
        self.assertEqual(summary["total"], "400")
        self.assertEqual(summary["average"], "200")
        self.assertEqual(summary["best"], "kirana")

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            InsightGenerator().generate({})


if __name__ == "__main__":
    unittest.main()
