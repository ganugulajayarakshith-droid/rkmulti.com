"""Tests for M05 Product Catalog — product_image."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product_image import ProductImage


class ProductImageTests(unittest.TestCase):
    def test_create(self) -> None:
        image = ProductImage("i1", "p1", "https://example.com/tomato.jpg", sort_order=1)
        self.assertEqual(image.sort_order, 1)

    def test_empty_url_raises(self) -> None:
        with self.assertRaises(ValueError):
            ProductImage("i1", "p1", "  ")

    def test_to_dict(self) -> None:
        data = ProductImage("i1", "p1", "u").to_dict()
        self.assertEqual(data["image_id"], "i1")


if __name__ == "__main__":
    unittest.main()
