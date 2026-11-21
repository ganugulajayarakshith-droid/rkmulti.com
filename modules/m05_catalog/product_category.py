"""M05 Product Catalog — product_category.

Purpose
-------
Product category reference (veg, fruits, kirana, water, etc.) with an
optional parent for a hierarchy.

Boundary
--------
* Data/reference only.

Code → tests/modules/m05_catalog/test_product_category.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine


class ProductCategory:
    def __init__(
        self,
        category_id: str,
        name: str,
        *,
        business_line: Optional[str] = None,
        parent_id: Optional[str] = None,
        is_active: bool = True,
    ) -> None:
        if not category_id.strip():
            raise ValueError("CAT-0001: category_id cannot be empty")
        if not name.strip():
            raise ValueError("CAT-0002: name cannot be empty")
        if business_line is not None:
            business_line = BusinessLine.parse(business_line).value
        self.category_id = category_id.strip()
        self.name = name.strip()
        self.business_line = business_line
        self.parent_id = parent_id
        self.is_active = is_active

    def to_dict(self) -> Dict[str, Any]:
        return {
            "category_id": self.category_id,
            "name": self.name,
            "business_line": self.business_line,
            "parent_id": self.parent_id,
            "is_active": self.is_active,
        }
