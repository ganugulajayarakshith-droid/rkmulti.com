"""Tests for M32 Need Prediction — prediction_feedback."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m32_need_prediction.prediction_feedback import PredictionFeedback, PredictionFeedbackStore


class PredictionFeedbackTests(unittest.TestCase):
    def test_invalid_outcome_raises(self) -> None:
        with self.assertRaises(ValueError):
            PredictionFeedback("c1", "rice", dt.date(2024, 1, 29), "maybe")

    def test_to_dict(self) -> None:
        feedback = PredictionFeedback(
            "c1", "rice", dt.date(2024, 1, 29), "accepted",
            actual_quantity="5", actual_on=dt.date(2024, 1, 30),
        )
        data = feedback.to_dict()
        self.assertEqual(data["outcome"], "accepted")
        self.assertEqual(data["actual_quantity"], "5")


class PredictionFeedbackStoreTests(unittest.TestCase):
    def test_add_and_filter(self) -> None:
        store = PredictionFeedbackStore()
        store.add(PredictionFeedback("c1", "rice", dt.date(2024, 1, 29), "rejected", actual_on=dt.date(2024, 2, 10)))
        store.add(PredictionFeedback("c1", "rice", dt.date(2024, 1, 29), "accepted", actual_on=dt.date(2024, 1, 31)))
        store.add(PredictionFeedback("c2", "water", dt.date(2024, 1, 29), "accepted"))
        self.assertEqual(len(store), 3)
        self.assertEqual(len(store.for_customer("c1")), 2)
        self.assertEqual(len(store.for_product("c1", "rice")), 2)

    def test_acceptance_rate(self) -> None:
        store = PredictionFeedbackStore()
        store.add(PredictionFeedback("c1", "rice", dt.date(2024, 1, 29), "rejected"))
        store.add(PredictionFeedback("c1", "rice", dt.date(2024, 1, 29), "accepted"))
        self.assertEqual(store.acceptance_rate("c1", "rice"), Decimal("0.5"))
        self.assertEqual(store.acceptance_rate("c1", "unknown"), Decimal("0"))

    def test_adjusted_cycle_days(self) -> None:
        store = PredictionFeedbackStore()
        predicted = dt.date(2024, 1, 29)
        store.add(PredictionFeedback("c1", "rice", predicted, "rejected", actual_on=predicted + dt.timedelta(days=12)))
        store.add(PredictionFeedback("c1", "rice", predicted, "accepted", actual_on=predicted + dt.timedelta(days=2)))
        # average delta = 7 -> base 28 + 7 = 35
        self.assertEqual(store.adjusted_cycle_days(28, "c1", "rice"), 35)
        self.assertEqual(store.adjusted_cycle_days(28, "c1", "unknown"), 28)

    def test_invalid_base_cycle_raises(self) -> None:
        with self.assertRaises(ValueError):
            PredictionFeedbackStore().adjusted_cycle_days(0, "c1", "rice")

    def test_add_type_error(self) -> None:
        with self.assertRaises(TypeError):
            PredictionFeedbackStore().add("not-feedback")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
