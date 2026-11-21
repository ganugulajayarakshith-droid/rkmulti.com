"""M05 Product Catalog — product_image.

Purpose
-------
Product image reference (URL, alt text, sort order).

Boundary
--------
* Data/reference only.

Code → tests/modules/m05_catalog/test_product_image.py · 🔒 locked (M05).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class ProductImage:
    def __init__(
        self,
        image_id: str,
        product_id: str,
        url: str,
        *,
        alt_text: str = "",
        sort_order: int = 0,
    ) -> None:
        if not image_id.strip():
            raise ValueError("IMG-0001: image_id cannot be empty")
        if not product_id.strip():
            raise ValueError("IMG-0002: product_id cannot be empty")
        if not url.strip():
            raise ValueError("IMG-0003: url cannot be empty")
        self.image_id = image_id.strip()
        self.product_id = product_id.strip()
        self.url = url.strip()
        self.alt_text = alt_text
        self.sort_order = sort_order

    def to_dict(self) -> Dict[str, Any]:
        return {
            "image_id": self.image_id,
            "product_id": self.product_id,
            "url": self.url,
            "alt_text": self.alt_text,
            "sort_order": self.sort_order,
        }
