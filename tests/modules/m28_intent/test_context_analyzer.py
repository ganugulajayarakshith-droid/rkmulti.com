"""Tests for M28 Intent & Entity — context_analyzer."""

from __future__ import annotations

import unittest

from modules.m28_intent.context_analyzer import ContextAnalyzer
from modules.m28_intent.request_parser import ParsedRequest


class ContextAnalyzerTests(unittest.TestCase):
    def test_missing_and_confidence(self) -> None:
        analyzer = ContextAnalyzer()
        request = ParsedRequest("order tomato", entities={"product": "tomato"})
        self.assertEqual(analyzer.missing_entities(request, ["product", "quantity"]), ["quantity"])
        self.assertEqual(analyzer.confidence(request, ["product", "quantity"]), 0.5)

    def test_full_confidence(self) -> None:
        analyzer = ContextAnalyzer()
        request = ParsedRequest("x", entities={"product": "tomato", "quantity": "2"})
        self.assertEqual(analyzer.confidence(request, ["product", "quantity"]), 1.0)


if __name__ == "__main__":
    unittest.main()
