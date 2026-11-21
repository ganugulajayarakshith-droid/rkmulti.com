"""Tests for M28 Intent & Entity — entity_extractor."""

from __future__ import annotations

import unittest

from modules.m28_intent.entity_extractor import EntityExtractor


class EntityExtractorTests(unittest.TestCase):
    def test_extract(self) -> None:
        extractor = EntityExtractor(products=["tomato", "potato"])
        entities = extractor.extract("2 kg tomato for veg")
        self.assertIn("quantities", entities)
        self.assertEqual(entities["product"], "tomato")
        self.assertEqual(entities["business_line"], "veg")

    def test_quantities(self) -> None:
        extractor = EntityExtractor()
        self.assertEqual(extractor.extract_quantities("2 kg and 1 litre"), [("2", "kg"), ("1", "litre")])


if __name__ == "__main__":
    unittest.main()
