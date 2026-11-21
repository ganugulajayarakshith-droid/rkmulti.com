"""M05 Product Catalog — product_subcategory.

Purpose
-------
Product subcategory reference, linked to a parent category.

Boundary
--------
* Data/reference only.

Code → tests/modules/m05_catalog/test_product_subcategory.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class ProductSubcategory:
    def __init__(
        self,
        subcategory_id: str,
        name: str,
        category_id: str,
        *,
        is_active: bool = True,
    ) -> None:
        if not subcategory_id.strip():
            raise ValueError("SCAT-0001: subcategory_id cannot be empty")
        if not name.strip():
            raise ValueError("SCAT-0002: name cannot be empty")
        if not category_id.strip():
            raise ValueError("SCAT-0003: category_id cannot be empty")
        self.subcategory_id = subcategory_id.strip()
        self.name = name.strip()
        self.category_id = category_id.strip()
        self.is_active = is_active

    def to_dict(self) -> Dict[str, Any]:
        return {
            "subcategory_id": self.subcategory_id,
            "name": self.name,
            "category_id": self.category_id,
            "is_active": self.is_active,
        }
