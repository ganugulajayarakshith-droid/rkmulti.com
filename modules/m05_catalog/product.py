"""M05 Product Catalog — product.

Purpose
-------
Core product value object: identity, name, category/subcategory, unit,
SKU, business_line, and description.

Boundary
--------
* Data/reference only (M05 rule). Pricing/stock/tax logic lives in
  M07 / M09 / M13.

Code → tests/modules/m05_catalog/test_product.py · 🔒 locked (M05).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

from modules.m02_business.business_line import BusinessLine


class Product:
    def __init__(
        self,
        product_id: str,
        name: str,
        *,
        category_id: Optional[str] = None,
        subcategory_id: Optional[str] = None,
        unit: str = "piece",
        sku: str = "",
        business_line: Optional[str] = None,
        description: str = "",
        is_active: bool = True,
        price: Optional[Decimal] = None,
        stock: Optional[int] = None,
    ) -> None:
        if not product_id.strip():
            raise ValueError("PRD-0001: product_id cannot be empty")
        if not name.strip():
            raise ValueError("PRD-0002: name cannot be empty")
        if business_line is not None:
            business_line = BusinessLine.parse(business_line).value
        self.product_id = product_id.strip()
        self.name = name.strip()
        self.category_id = category_id
        self.subcategory_id = subcategory_id
        self.unit = unit
        self.sku = sku
        self.business_line = business_line
        self.description = description
        self.is_active = is_active
        self.price = Decimal(str(price)) if price is not None else None
        self.stock = stock

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product_id": self.product_id,
            "name": self.name,
            "category_id": self.category_id,
            "subcategory_id": self.subcategory_id,
            "unit": self.unit,
            "sku": self.sku,
            "business_line": self.business_line,
            "description": self.description,
            "is_active": self.is_active,
            "price": str(self.price) if self.price is not None else None,
            "stock": self.stock,
        }
