"""Tests for M32 Need Prediction — stock_aware_suggestion."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m32_need_prediction.need_predictor import NeedPrediction
from modules.m32_need_prediction.reorder_prediction import ReorderPrediction
from modules.m32_need_prediction.stock_aware_suggestion import StockAwareSuggester


class StockAwareSuggestionTests(unittest.TestCase):
    def _needs(self) -> list:
        rice = NeedPrediction(ReorderPrediction("c1", "rice", dt.date(2024, 2, 26), Decimal("5")))
        water = NeedPrediction(ReorderPrediction("c1", "water", dt.date(2024, 2, 26), Decimal("2")))
        return [rice, water]

    def test_suggest_when_shortfall_and_skip_when_stocked(self) -> None:
        suggester = StockAwareSuggester({"rice": "10", "water": "1"})
        result = suggester.suggest(self._needs())
        self.assertEqual(result[0].action, "skip")
        self.assertEqual(result[0].shortfall, Decimal("0"))
        self.assertEqual(result[1].action, "suggest")
        self.assertEqual(result[1].shortfall, Decimal("1"))

    def test_suggestions_and_skipped_filters(self) -> None:
        suggester = StockAwareSuggester({"rice": "10"})
        suggestions = suggester.suggestions(self._needs())
        skipped = suggester.skipped(self._needs())
        self.assertEqual([s.need.reorder.product for s in suggestions], ["water"])
        self.assertEqual([s.need.reorder.product for s in skipped], ["rice"])

    def test_set_stock(self) -> None:
        suggester = StockAwareSuggester()
        suggester.set_stock("rice", "5")
        self.assertEqual(suggester.stock_of("rice"), Decimal("5"))

    def test_invalid_stock_raises(self) -> None:
        with self.assertRaises(ValueError):
            StockAwareSuggester({"rice": "abc"})


if __name__ == "__main__":
    unittest.main()
