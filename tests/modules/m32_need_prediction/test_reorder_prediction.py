"""Tests for M32 Need Prediction — reorder_prediction."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m31_commerce_brain.purchase_pattern import PurchasePattern
from modules.m32_need_prediction.reorder_prediction import ReorderPrediction, ReorderPredictor


class ReorderPredictionTests(unittest.TestCase):
    def test_is_due(self) -> None:
        prediction = ReorderPrediction("c1", "rice", dt.date(2024, 2, 26), Decimal("5"))
        self.assertTrue(prediction.is_due(dt.date(2024, 2, 26)))
        self.assertFalse(prediction.is_due(dt.date(2024, 2, 25)))

    def test_invalid_input_raises(self) -> None:
        with self.assertRaises(ValueError):
            ReorderPrediction("", "rice", dt.date(2024, 1, 1), Decimal("1"))
        with self.assertRaises(ValueError):
            ReorderPrediction("c1", "rice", dt.date(2024, 1, 1), Decimal("-1"))
        with self.assertRaises(ValueError):
            ReorderPrediction("c1", "rice", dt.date(2024, 1, 1), Decimal("1"), confidence="1.5")


class ReorderPredictorTests(unittest.TestCase):
    def _rice_pattern(self) -> PurchasePattern:
        pattern = PurchasePattern("c1", "rice", business_line="kirana", unit="kg")
        pattern.record_purchase("5", "250", on=dt.date(2024, 1, 1))
        pattern.record_purchase("5", "250", on=dt.date(2024, 1, 29))
        return pattern

    def test_predict_uses_cycle_and_pattern(self) -> None:
        prediction = ReorderPredictor().predict(self._rice_pattern(), on=dt.date(2024, 2, 1))
        self.assertIsNotNone(prediction)
        self.assertEqual(prediction.predicted_on, dt.date(2024, 2, 26))
        self.assertEqual(prediction.suggested_quantity, Decimal("5.00"))
        self.assertEqual(prediction.business_line, "kirana")

    def test_predict_returns_none_for_unknown_product(self) -> None:
        pattern = PurchasePattern("c1", "toothpaste", quantity="1", last_purchase_on=dt.date(2024, 1, 1))
        self.assertIsNone(ReorderPredictor().predict(pattern))

    def test_confidence_tiers(self) -> None:
        predictor = ReorderPredictor()
        pattern = PurchasePattern("c1", "rice", business_line="kirana", unit="kg")
        dates = [
            dt.date(2024, 1, 1),
            dt.date(2024, 1, 29),
            dt.date(2024, 2, 26),
            dt.date(2024, 3, 25),
            dt.date(2024, 4, 22),
        ]
        for index, purchase_on in enumerate(dates):
            pattern.record_purchase("5", "250", on=purchase_on)
            if index == 2:
                self.assertEqual(predictor.predict(pattern).confidence, Decimal("0.70"))
        self.assertEqual(predictor.predict(pattern).confidence, Decimal("0.85"))


    def test_predict_all_skips_empty(self) -> None:
        empty = PurchasePattern("c1", "rice", business_line="kirana", unit="kg")
        self.assertEqual(ReorderPredictor().predict_all([empty]), [])


if __name__ == "__main__":
    unittest.main()
