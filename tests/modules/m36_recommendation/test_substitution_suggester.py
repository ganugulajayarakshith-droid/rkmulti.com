"""Tests for M36 Recommendation — substitution_suggester."""

from __future__ import annotations

import unittest

from modules.m36_recommendation.substitution_suggester import SubstitutionSuggester


class SubstitutionSuggesterTests(unittest.TestCase):
    def test_suggest(self) -> None:
        suggester = SubstitutionSuggester({"rice": ["brown rice", "broken rice"]})
        self.assertEqual(suggester.suggest("rice"), ["brown rice", "broken rice"])

    def test_filter_by_available(self) -> None:
        suggester = SubstitutionSuggester({"rice": ["brown rice", "broken rice"]})
        self.assertEqual(suggester.suggest("rice", available=["broken rice"]), ["broken rice"])

    def test_unknown_product_returns_empty(self) -> None:
        self.assertEqual(SubstitutionSuggester().suggest("unknown"), [])

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            SubstitutionSuggester().set_substitutes("", ["a"])
        with self.assertRaises(TypeError):
            SubstitutionSuggester().set_substitutes("a", "not-a-list")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
