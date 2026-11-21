"""Tests for M54 Copilot — copilot_engine."""

from __future__ import annotations

import unittest

from modules.m54_copilot.copilot_engine import CopilotEngine


class CopilotEngineTests(unittest.TestCase):
    def test_ask_with_metrics(self) -> None:
        result = CopilotEngine().ask("veg sales", {"veg": "100", "kirana": "300"})
        self.assertEqual(result["interpretation"]["intent"], "sales")
        self.assertEqual(result["summary"]["total"], "400")
        self.assertIn("narrative", result)

    def test_ask_without_metrics(self) -> None:
        result = CopilotEngine().ask("veg sales")
        self.assertNotIn("narrative", result)


if __name__ == "__main__":
    unittest.main()
