"""M05 Product Catalog — product_repository.

Purpose
-------
In-memory repository for products with common lookups.

Boundary
--------
* Storage/lookup only. No business logic.

Code → tests/modules/m05_catalog/test_product_repository.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import List, Optional

from modules.m05_catalog.product import Product


class ProductRepository:
    def __init__(self) -> None:
        self._products = {}

    def add(self, product: Product) -> Product:
        self._products[product.product_id] = product
        return product

    def get(self, product_id: str) -> Optional[Product]:
        return self._products.get(product_id)

    def remove(self, product_id: str) -> bool:
        return self._products.pop(product_id, None) is not None

    def all(self) -> List[Product]:
        return list(self._products.values())

    def find_by_sku(self, sku: str) -> Optional[Product]:
        for product in self._products.values():
            if product.sku == sku:
                return product
        return None

    def find_by_category(self, category_id: str) -> List[Product]:
        return [p for p in self._products.values() if p.category_id == category_id]

    def find_by_business_line(self, business_line: str) -> List[Product]:
        return [
            p for p in self._products.values() if p.business_line == business_line
        ]

    def find_by_name(self, name_substring: str) -> List[Product]:
        needle = name_substring.strip().lower()
        return [p for p in self._products.values() if needle in p.name.lower()]

    def __len__(self) -> int:
        return len(self._products)
