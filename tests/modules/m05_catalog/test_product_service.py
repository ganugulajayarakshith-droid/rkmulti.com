"""Tests for M05 Product Catalog — product_service."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product import Product
from modules.m05_catalog.product_service import ProductService


class ProductServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.service = ProductService()

    def test_create(self) -> None:
        product = self.service.create(Product("p1", "Tomato"))
        self.assertEqual(self.service.get("p1"), product)
        self.assertEqual(self.service.count(), 1)

    def test_create_duplicate_raises(self) -> None:
        self.service.create(Product("p1", "Tomato"))
        with self.assertRaises(ValueError):
            self.service.create(Product("p1", "Tomato 2"))

    def test_update(self) -> None:
        self.service.create(Product("p1", "Tomato"))
        self.service.update("p1", name="Cherry Tomato")
        self.assertEqual(self.service.get("p1").name, "Cherry Tomato")

    def test_update_unknown_field_raises(self) -> None:
        self.service.create(Product("p1", "Tomato"))
        with self.assertRaises(ValueError):
            self.service.update("p1", nope="x")

    def test_deactivate_and_activate(self) -> None:
        self.service.create(Product("p1", "Tomato"))
        self.assertFalse(self.service.deactivate("p1").is_active)
        self.assertTrue(self.service.activate("p1").is_active)

    def test_delete(self) -> None:
        self.service.create(Product("p1", "Tomato"))
        self.assertTrue(self.service.delete("p1"))
        self.assertFalse(self.service.delete("p1"))


if __name__ == "__main__":
    unittest.main()
