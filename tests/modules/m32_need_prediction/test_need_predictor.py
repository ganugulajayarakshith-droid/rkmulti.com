"""Tests for M32 Need Prediction — need_predictor."""

from __future__ import annotations

import datetime as dt
import unittest

from modules.m31_commerce_brain.purchase_pattern import PurchasePattern
from modules.m32_need_prediction.need_predictor import NeedPredictor


class NeedPredictorTests(unittest.TestCase):
    def _patterns(self) -> list:
        rice = PurchasePattern("c1", "rice", business_line="kirana", unit="kg")
        rice.record_purchase("5", "250", on=dt.date(2024, 1, 1))
        water = PurchasePattern("c1", "water", business_line="ro_water", unit="can")
        water.record_purchase("2", "40", on=dt.date(2024, 2, 5))
        return [rice, water]

    def test_predict_ranks_due_first(self) -> None:
        needs = NeedPredictor().predict(self._patterns(), on=dt.date(2024, 2, 10))
        self.assertEqual(len(needs), 2)
        self.assertEqual(needs[0].urgency, "due")
        self.assertEqual(needs[0].reorder.product, "rice")

    def test_due_and_soon_filters(self) -> None:
        predictor = NeedPredictor()
        needs = predictor.predict(self._patterns(), on=dt.date(2024, 2, 10))
        self.assertEqual(len(predictor.due(needs)), 1)
        self.assertEqual(len(predictor.soon(needs)), 1)

    def test_reason_populated(self) -> None:
        needs = NeedPredictor().predict(self._patterns(), on=dt.date(2024, 2, 10))
        for need in needs:
            self.assertTrue(need.reason)
            self.assertIn(need.urgency, {"due", "soon", "planned"})


if __name__ == "__main__":
    unittest.main()
