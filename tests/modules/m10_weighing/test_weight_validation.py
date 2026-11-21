"""Tests for M10 Weighing — weight_validation."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m10_weighing.weight_validation import WeightValidation


class WeightValidationTests(unittest.TestCase):
    def test_deviation(self) -> None:
        validator = WeightValidation()
        self.assertEqual(validator.deviation_percent("2.0", "2.2"), Decimal("10"))

    def test_check_within_tolerance(self) -> None:
        validator = WeightValidation(tolerance_percent="5")
        self.assertTrue(validator.check("2.0", "2.05").ok)
        self.assertFalse(validator.check("2.0", "2.2").ok)


if __name__ == "__main__":
    unittest.main()
