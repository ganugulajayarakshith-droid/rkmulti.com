"""Tests for M28 Intent & Entity — request_parser."""

from __future__ import annotations

import unittest

from modules.m28_intent.entity_extractor import EntityExtractor
from modules.m28_intent.intent_detector import IntentDetector
from modules.m28_intent.request_parser import RequestParser


class RequestParserTests(unittest.TestCase):
    def test_parse(self) -> None:
        parser = RequestParser(
            IntentDetector(),
            EntityExtractor(products=["tomato"]),
        )
        request = parser.parse("I want 2 kg tomato")
        self.assertEqual(request.intent, "order")
        self.assertEqual(request.entities["product"], "tomato")


if __name__ == "__main__":
    unittest.main()
