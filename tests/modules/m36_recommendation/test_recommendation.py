"""Tests for M36 Recommendation — recommendation."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m31_commerce_brain.purchase_pattern import PurchasePattern
from modules.m36_recommendation.recommendation import Recommendation, RecommendationEngine


class RecommendationEngineTests(unittest.TestCase):
    def _patterns(self) -> list:
        rice = PurchasePattern("c1", "rice", business_line="kirana", unit="kg")
        rice.record_purchase("5", "250", on=dt.date(2024, 1, 1))
        rice.record_purchase("5", "250", on=dt.date(2024, 1, 29))
        water = PurchasePattern("c1", "water", business_line="ro_water", unit="can")
        water.record_purchase("2", "40", on=dt.date(2024, 1, 1))
        return [rice, water]

    def test_recommend_ranks_by_score(self) -> None:
        recommendations = RecommendationEngine().recommend(self._patterns())
        self.assertEqual(recommendations[0].product, "rice")
        self.assertEqual(recommendations[0].score, Decimal("10.00"))

    def test_recommend_limit(self) -> None:
        recommendations = RecommendationEngine().recommend(self._patterns(), limit=1)
        self.assertEqual(len(recommendations), 1)

    def test_recommend_skips_empty_pattern(self) -> None:
        empty = PurchasePattern("c1", "rice", business_line="kirana", unit="kg")
        self.assertEqual(RecommendationEngine().recommend([empty]), [])


class RecommendationTests(unittest.TestCase):
    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            Recommendation("", "rice", "kirana", "1")
        with self.assertRaises(ValueError):
            Recommendation("c1", "", "kirana", "1")
        with self.assertRaises(ValueError):
            Recommendation("c1", "rice", "kirana", "-1")


if __name__ == "__main__":
    unittest.main()
