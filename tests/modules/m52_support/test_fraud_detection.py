"""Tests for M52 Support — fraud_detection."""

from __future__ import annotations

import unittest

from modules.m52_support.fraud_detection import FraudDetection


class FraudDetectionTests(unittest.TestCase):
    def test_high_amount_and_velocity_fraudulent(self) -> None:
        detector = FraudDetection(amount_threshold="5000", velocity_threshold=5)
        result = detector.assess("12000", 8)
        self.assertTrue(result["fraudulent"])
        self.assertEqual(result["score"], 100)

    def test_normal_not_fraudulent(self) -> None:
        detector = FraudDetection(amount_threshold="5000", velocity_threshold=5)
        result = detector.assess("100", 1)
        self.assertFalse(result["fraudulent"])


if __name__ == "__main__":
    unittest.main()
