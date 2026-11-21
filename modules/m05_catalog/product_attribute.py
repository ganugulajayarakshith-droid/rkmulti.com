"""M05 Product Catalog — product_attribute.

Purpose
-------
Key/value attribute attached to a product or variant (size, brand,
origin, grade).

Boundary
--------
* Data/reference only.

Code → tests/modules/m05_catalog/test_product_attribute.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class ProductAttribute:
    def __init__(
        self,
        attribute_id: str,
        product_id: str,
        key: str,
        value: str,
        *,
        variant_id: Optional[str] = None,
    ) -> None:
        if not attribute_id.strip():
            raise ValueError("ATTR-0001: attribute_id cannot be empty")
        if not product_id.strip():
            raise ValueError("ATTR-0002: product_id cannot be empty")
        if not key.strip():
            raise ValueError("ATTR-0003: key cannot be empty")
        self.attribute_id = attribute_id.strip()
        self.product_id = product_id.strip()
        self.key = key.strip().lower()
        self.value = value
        self.variant_id = variant_id

    def to_dict(self) -> Dict[str, Any]:
        return {
            "attribute_id": self.attribute_id,
            "product_id": self.product_id,
            "variant_id": self.variant_id,
            "key": self.key,
            "value": self.value,
        }
