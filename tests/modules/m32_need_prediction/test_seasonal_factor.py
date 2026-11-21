"""Tests for M32 Need Prediction — seasonal_factor."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m32_need_prediction.seasonal_factor import SeasonalFactor, SeasonalFactorCatalog


class SeasonalFactorTests(unittest.TestCase):
    def test_apply(self) -> None:
        factor = SeasonalFactor("water", 5, "1.25", reason="summer")
        self.assertEqual(factor.apply("10"), Decimal("12.50"))

    def test_catalog_factor_for_defaults_to_one(self) -> None:
        catalog = SeasonalFactorCatalog()
        self.assertEqual(catalog.factor_for("water", 5), Decimal("1"))
        catalog.set(SeasonalFactor("water", 5, "1.5"))
        self.assertEqual(catalog.factor_for("water", 5), Decimal("1.5"))
        self.assertEqual(catalog.apply("water", 5, "10"), Decimal("15.00"))

    def test_month_of(self) -> None:
        self.assertEqual(SeasonalFactorCatalog().month_of(dt.date(2024, 5, 1)), 5)

    def test_invalid_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            SeasonalFactor("", 5, "1")
        with self.assertRaises(ValueError):
            SeasonalFactor("water", 0, "1")
        with self.assertRaises(ValueError):
            SeasonalFactor("water", 13, "1")
        with self.assertRaises(ValueError):
            SeasonalFactor("water", 5, "-1")


if __name__ == "__main__":
    unittest.main()
