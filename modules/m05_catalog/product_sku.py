"""M05 Product Catalog — product_sku.

Purpose
-------
SKU generation and validation for catalogue items.

Boundary
--------
* Data/reference only.

Code → tests/modules/m05_catalog/test_product_sku.py · 🔒 locked (M05).
"""

from __future__ import annotations

import re

_SKU_RE = re.compile(r"^[A-Z0-9][A-Z0-9\-]{2,31}$")


def validate_sku(sku: str) -> bool:
    """True for a well-formed SKU (3-32 uppercase alphanumerics/dashes)."""
    if not isinstance(sku, str):
        return False
    return bool(_SKU_RE.match(sku.strip().upper()))


def generate_sku(business_line: str, category_code: str, sequence: int) -> str:
    """Deterministic SKU: ``{business_line[:3]}-{category_code}-{seq:04d}``."""
    if not business_line.strip():
        raise ValueError("SKU-0001: business_line cannot be empty")
    if not category_code.strip():
        raise ValueError("SKU-0002: category_code cannot be empty")
    if sequence < 0:
        raise ValueError("SKU-0003: sequence must be >= 0")
    bl = business_line.strip().upper()[:3]
    cat = category_code.strip().upper()[:6]
    return f"{bl}-{cat}-{sequence:04d}"
