"""M05 Product Catalog — product_offer.

Purpose
-------
Offer reference attached to a product. Offer evaluation/eligibility logic
lives in M35.

Boundary
--------
* Data/reference only. Money uses Decimal.

Code → tests/modules/m05_catalog/test_product_offer.py · 🔒 locked (M05).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, Optional

_VALID_TYPES = {"percent", "flat", "buy_one_get_one"}


class ProductOffer:
    def __init__(
        self,
        offer_id: str,
        product_id: str,
        offer_type: str,
        value: object,
        *,
        description: str = "",
        is_active: bool = True,
    ) -> None:
        if not offer_id.strip():
            raise ValueError("OFFER-0001: offer_id cannot be empty")
        if not product_id.strip():
            raise ValueError("OFFER-0002: product_id cannot be empty")
        if offer_type not in _VALID_TYPES:
            raise ValueError(f"OFFER-0003: invalid offer_type {offer_type!r}")
        self.offer_id = offer_id.strip()
        self.product_id = product_id.strip()
        self.offer_type = offer_type
        self.value = Decimal(str(value))
        self.description = description
        self.is_active = is_active

    def to_dict(self) -> Dict[str, Any]:
        return {
            "offer_id": self.offer_id,
            "product_id": self.product_id,
            "offer_type": self.offer_type,
            "value": str(self.value),
            "description": self.description,
            "is_active": self.is_active,
        }
