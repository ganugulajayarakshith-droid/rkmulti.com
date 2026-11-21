"""M05 Product Catalog — product_search.

Purpose
-------
Simple catalogue search by name/category/SKU (data lookup). The full
search & discovery engine lives in M06.

Boundary
--------
* Lookup only. No ranking/pricing.

Code → tests/modules/m05_catalog/test_product_search.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import List

from modules.m05_catalog.product_repository import ProductRepository


class ProductSearch:
    def __init__(self, repository: ProductRepository) -> None:
        self.repository = repository

    def search(
        self,
        query: str,
        *,
        category_id: str = None,
        business_line: str = None,
    ) -> List:
        results = self.repository.find_by_name(query) if query.strip() else self.repository.all()
        if category_id:
            results = [p for p in results if p.category_id == category_id]
        if business_line:
            results = [p for p in results if p.business_line == business_line]
        return results

    def by_sku(self, sku: str):
        return self.repository.find_by_sku(sku)
