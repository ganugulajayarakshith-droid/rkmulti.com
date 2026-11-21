"""Tests for M28 Intent & Entity — language_normalizer."""

from __future__ import annotations

import unittest

from modules.m28_intent.language_normalizer import LanguageNormalizer


class LanguageNormalizerTests(unittest.TestCase):
    def test_normalize(self) -> None:
        normalizer = LanguageNormalizer()
        self.assertEqual(normalizer.normalize("  Order   2 KG   Tomato "), "order 2 kg tomato")


if __name__ == "__main__":
    unittest.main()
