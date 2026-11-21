"""Tests for M28 Intent & Entity — intent_detector."""

from __future__ import annotations

import unittest

from modules.m28_intent.intent_detector import IntentDetector


class IntentDetectorTests(unittest.TestCase):
    def test_detect(self) -> None:
        detector = IntentDetector()
        self.assertEqual(detector.detect("I want 2 kg tomato"), "order")
        self.assertEqual(detector.detect("track my delivery"), "status")

    def test_no_match(self) -> None:
        self.assertIsNone(IntentDetector().detect("xyzzy"))

    def test_add_pattern(self) -> None:
        detector = IntentDetector()
        detector.add_pattern("refund", "refund")
        self.assertEqual(detector.detect("please refund my money"), "refund")


if __name__ == "__main__":
    unittest.main()
