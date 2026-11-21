"""Tests for M21 Delivery Intelligence — delay_detector."""

from __future__ import annotations

import unittest

from modules.m21_delivery_intelligence.delay_detector import DelayDetector


class DelayDetectorTests(unittest.TestCase):
    def test_detect(self) -> None:
        detector = DelayDetector(threshold_minutes=15)
        delayed = detector.detect([("d1", 50, 30), ("d2", 35, 30)])
        self.assertEqual(delayed, ["d1"])

    def test_is_delayed(self) -> None:
        detector = DelayDetector()
        self.assertTrue(detector.is_delayed(50, 30))
        self.assertFalse(detector.is_delayed(35, 30))


if __name__ == "__main__":
    unittest.main()
