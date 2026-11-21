"""M05 Product Catalog — product_variant.

Purpose
-------
Product variant (size, grade, flavour) with attribute values and SKU.

Boundary
--------
* Data/reference only.

Code → tests/modules/m05_catalog/test_product_variant.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class ProductVariant:
    def __init__(
        self,
        variant_id: str,
        product_id: str,
        name: str,
        *,
        attributes: Optional[Dict[str, str]] = None,
        sku: str = "",
        is_active: bool = True,
    ) -> None:
        if not variant_id.strip():
            raise ValueError("VAR-0001: variant_id cannot be empty")
        if not product_id.strip():
            raise ValueError("VAR-0002: product_id cannot be empty")
        if not name.strip():
            raise ValueError("VAR-0003: name cannot be empty")
        self.variant_id = variant_id.strip()
        self.product_id = product_id.strip()
        self.name = name.strip()
        self.attributes = dict(attributes or {})
        self.sku = sku
        self.is_active = is_active

    def get_attribute(self, key: str) -> Optional[str]:
        return self.attributes.get(key)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "variant_id": self.variant_id,
            "product_id": self.product_id,
            "name": self.name,
            "attributes": dict(self.attributes),
            "sku": self.sku,
            "is_active": self.is_active,
        }
