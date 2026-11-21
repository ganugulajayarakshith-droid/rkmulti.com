"""Tests for M36 Recommendation — personalization."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m36_recommendation.personalization import Personalization
from modules.m36_recommendation.recommendation import Recommendation


class PersonalizationTests(unittest.TestCase):
    def test_rerank_boosts_favorites(self) -> None:
        personalization = Personalization({"c1": {"favorite_products": ["water"]}})
        recommendations = [
            Recommendation("c1", "rice", "kirana", "10"),
            Recommendation("c1", "water", "ro_water", "5"),
        ]
        reranked = personalization.rerank(recommendations)
        self.assertEqual(reranked[0].product, "water")
        self.assertEqual(reranked[0].score, Decimal("15"))

    def test_preference_lookup(self) -> None:
        personalization = Personalization()
        personalization.set_preferences("c1", {"language": "te"})
        self.assertEqual(personalization.preference("c1", "language"), "te")
        self.assertEqual(personalization.preference("c1", "missing", "en"), "en")


if __name__ == "__main__":
    unittest.main()
