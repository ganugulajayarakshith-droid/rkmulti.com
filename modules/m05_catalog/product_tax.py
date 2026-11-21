"""M05 Product Catalog — product_tax.

Purpose
-------
Tax reference (HSN code + rate) attached to a product or category.
Tax calculation lives in M13/M40.

Boundary
--------
* Data/reference only. Rate uses Decimal.

Code → tests/modules/m05_catalog/test_product_tax.py · 🔒 locked (M05).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional


class ProductTax:
    def __init__(
        self,
        tax_id: str,
        hsn_code: str,
        tax_rate: object,
        *,
        product_id: Optional[str] = None,
        category_id: Optional[str] = None,
    ) -> None:
        if not tax_id.strip():
            raise ValueError("TAX-0001: tax_id cannot be empty")
        if not hsn_code.strip():
            raise ValueError("TAX-0002: hsn_code cannot be empty")
        rate = Decimal(str(tax_rate))
        if rate < 0:
            raise ValueError("TAX-0003: tax_rate cannot be negative")
        self.tax_id = tax_id.strip()
        self.hsn_code = hsn_code.strip()
        self.tax_rate = rate
        self.product_id = product_id
        self.category_id = category_id

    def to_dict(self) -> Dict[str, Any]:
        return {
            "tax_id": self.tax_id,
            "hsn_code": self.hsn_code,
            "tax_rate": str(self.tax_rate),
            "product_id": self.product_id,
            "category_id": self.category_id,
        }
