"""M05 Product Catalog — product_supplier.

Purpose
-------
Link a product to a supplier with cost price and primary flag.

Boundary
--------
* Data/reference only. Money uses Decimal. Supplier logic lives in M08.

Code → tests/modules/m05_catalog/test_product_supplier.py · 🔒 locked (M05).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class ProductSupplier:
    def __init__(
        self,
        product_id: str,
        supplier_id: str,
        *,
        supplier_sku: str = "",
        cost_price: Optional[object] = None,
        is_primary: bool = False,
    ) -> None:
        if not product_id.strip():
            raise ValueError("PSUP-0001: product_id cannot be empty")
        if not supplier_id.strip():
            raise ValueError("PSUP-0002: supplier_id cannot be empty")
        self.product_id = product_id.strip()
        self.supplier_id = supplier_id.strip()
        self.supplier_sku = supplier_sku
        self.cost_price = (
            Decimal(str(cost_price)) if cost_price is not None else None
        )
        self.is_primary = is_primary

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product_id": self.product_id,
            "supplier_id": self.supplier_id,
            "supplier_sku": self.supplier_sku,
            "cost_price": str(self.cost_price) if self.cost_price is not None else None,
            "is_primary": self.is_primary,
        }
