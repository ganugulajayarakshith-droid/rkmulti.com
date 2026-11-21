"""Tests for M06 Search & Discovery — spell_corrector."""

from __future__ import annotations

import unittest

from modules.m06_search.spell_corrector import SpellCorrector, levenshtein


class LevenshteinTests(unittest.TestCase):
    def test_known_distances(self) -> None:
        self.assertEqual(levenshtein("kitten", "sitting"), 3)
        self.assertEqual(levenshtein("", "abc"), 3)
        self.assertEqual(levenshtein("abc", "abc"), 0)


class SpellCorrectorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.corrector = SpellCorrector()
        self.corrector.train(["tomato", "potato", "onion"])

    def test_known_word_returns_itself(self) -> None:
        self.assertEqual(self.corrector.correct("tomato"), "tomato")

    def test_corrects_single_typo(self) -> None:
        self.assertEqual(self.corrector.correct("tomaato"), "tomato")
        self.assertEqual(self.corrector.correct("potata"), "potato")

    def test_unknown_word_returns_none(self) -> None:
        self.assertIsNone(self.corrector.correct("zzzz"))

    def test_suggest_returns_ranked_candidates(self) -> None:
        suggestions = self.corrector.suggest("potata", limit=5)
        self.assertIn("potato", suggestions)

    def test_is_known(self) -> None:
        self.assertTrue(self.corrector.is_known("tomato"))
        self.assertFalse(self.corrector.is_known("tomatoo"))

    def test_vocabulary(self) -> None:
        self.assertIn("tomato", self.corrector.vocabulary())

    def test_edits1(self) -> None:
        edits = self.corrector.edits1("cat")
        self.assertIn("bat", edits)  # replace
        self.assertIn("cats", edits)  # insert
        self.assertIn("at", edits)  # delete

    def test_add_word_weighting(self) -> None:
        corrector = SpellCorrector()
        corrector.add_word("tomato", weight=5)
        corrector.add_word("tomate", weight=1)
        self.assertEqual(corrector.correct("tomato"), "tomato")


if __name__ == "__main__":
    unittest.main()
