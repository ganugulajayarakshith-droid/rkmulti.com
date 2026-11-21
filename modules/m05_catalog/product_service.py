"""M05 Product Catalog — product_service.

Purpose
-------
Product CRUD service over a repository: create, update, activate,
deactivate, delete.

Boundary
--------
* Data operations only. No pricing/stock logic.

Code → tests/modules/m05_catalog/test_product_service.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from modules.m05_catalog.product import Product
from modules.m05_catalog.product_repository import ProductRepository


class ProductService:
    def __init__(self, repository: Optional[ProductRepository] = None) -> None:
        self.repository = repository or ProductRepository()

    def create(self, product: Product) -> Product:
        if self.repository.get(product.product_id) is not None:
            raise ValueError("PS-0001: product already exists")
        return self.repository.add(product)

    def get(self, product_id: str) -> Optional[Product]:
        return self.repository.get(product_id)

    def update(self, product_id: str, **changes: Any) -> Product:
        product = self.repository.get(product_id)
        if product is None:
            raise ValueError(f"PS-0002: unknown product {product_id!r}")
        for field, value in changes.items():
            if not hasattr(product, field):
                raise ValueError(f"PS-0003: unknown field {field!r}")
            setattr(product, field, value)
        return product

    def deactivate(self, product_id: str) -> Product:
        return self.update(product_id, is_active=False)

    def activate(self, product_id: str) -> Product:
        return self.update(product_id, is_active=True)

    def delete(self, product_id: str) -> bool:
        return self.repository.remove(product_id)

    def list(self) -> list:
        return self.repository.all()

    def count(self) -> int:
        return len(self.repository)
