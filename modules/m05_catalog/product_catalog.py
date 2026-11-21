"""M05 Product Catalog — product_catalog.

Purpose
-------
Named collection of products (a catalogue) with add/remove/list.

Boundary
--------
* Data/reference only.

Code → tests/modules/m05_catalog/test_product_catalog.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional

from modules.m05_catalog.product import Product


class ProductCatalog:
    def __init__(self, catalog_id: str, name: str) -> None:
        if not catalog_id.strip():
            raise ValueError("CATALOG-0001: catalog_id cannot be empty")
        if not name.strip():
            raise ValueError("CATALOG-0002: name cannot be empty")
        self.catalog_id = catalog_id.strip()
        self.name = name.strip()
        self._products: Dict[str, Product] = {}

    def add(self, product: Product) -> None:
        self._products[product.product_id] = product

    def add_many(self, products: Iterable[Product]) -> None:
        for product in products:
            self.add(product)

    def remove(self, product_id: str) -> bool:
        return self._products.pop(product_id, None) is not None

    def get(self, product_id: str) -> Optional[Product]:
        return self._products.get(product_id)

    def products(self) -> List[Product]:
        return list(self._products.values())

    def product_ids(self) -> List[str]:
        return list(self._products)

    def __len__(self) -> int:
        return len(self._products)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "catalog_id": self.catalog_id,
            "name": self.name,
            "product_ids": list(self._products),
        }
