"""Tests for M05 Product Catalog — product_quality."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product_quality import ProductQuality, QualityGrade


class ProductQualityTests(unittest.TestCase):
    def test_create(self) -> None:
        quality = ProductQuality("p1", "A")
        self.assertEqual(quality.grade, "a")

    def test_invalid_grade_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductQuality("p1", "Z")

    def test_grade_enum(self) -> None:
        self.assertEqual(QualityGrade.parse("PREMIUM"), QualityGrade.PREMIUM)


if __name__ == "__main__":
    unittest.main()
