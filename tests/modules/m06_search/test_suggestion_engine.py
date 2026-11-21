"""Tests for M06 Search & Discovery — suggestion_engine."""

from __future__ import annotations

import unittest

from modules.m06_search.suggestion_engine import SuggestionEngine


class SuggestionEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = SuggestionEngine()
        self.engine.add_terms(
            ["sugar", "sugar free", "salt", "sabudana"], weight=1.0
        )

    def test_suggest_by_prefix(self) -> None:
        terms = [s.term for s in self.engine.suggest("su")]
        self.assertIn("sugar", terms)
        self.assertIn("sugar free", terms)

    def test_suggest_unknown_prefix(self) -> None:
        self.assertEqual(self.engine.suggest("zz"), [])

    def test_suggest_respects_limit(self) -> None:
        self.assertEqual(len(self.engine.suggest("s", limit=2)), 2)

    def test_weight_ordering(self) -> None:
        engine = SuggestionEngine()
        engine.add_term("sugar", weight=1.0)
        engine.add_term("sugar free", weight=10.0)
        terms = [s.term for s in engine.suggest("sug")]
        self.assertEqual(terms[0], "sugar free")

    def test_did_you_mean(self) -> None:
        engine = SuggestionEngine()
        engine.add_terms(["tomato", "potato"])
        self.assertEqual(engine.did_you_mean("tomaato"), ["tomato"])
        self.assertEqual(engine.did_you_mean("tomato"), [])

    def test_remove_term(self) -> None:
        self.assertTrue(self.engine.remove_term("sugar"))
        self.assertNotIn("sugar", [s.term for s in self.engine.suggest("su")])
        self.assertFalse(self.engine.remove_term("sugar"))

    def test_top_terms(self) -> None:
        terms = [s.term for s in self.engine.top_terms(limit=10)]
        self.assertIn("sugar", terms)

    def test_contains(self) -> None:
        self.assertIn("sugar", self.engine)
        self.assertNotIn("nope", self.engine)


if __name__ == "__main__":
    unittest.main()
