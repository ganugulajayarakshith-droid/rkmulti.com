"""M11 Cart — wishlist.

Purpose
-------
Saved products a customer wants to buy later.

Boundary
--------
* Wishlist data. No pricing/stock logic.

Code → tests/modules/m11_cart/test_wishlist.py · 🔒 locked (M11).
"""

from __future__ import annotations

from typing import List, Optional


class Wishlist:
    def __init__(self, customer_id: str) -> None:
        if not customer_id.strip():
            raise ValueError("WL-0001: customer_id cannot be empty")
        self.customer_id = customer_id.strip()
        self._products: List[str] = []

    def add(self, product_id: str) -> None:
        if product_id not in self._products:
            self._products.append(product_id)

    def remove(self, product_id: str) -> bool:
        if product_id in self._products:
            self._products.remove(product_id)
            return True
        return False

    def contains(self, product_id: str) -> bool:
        return product_id in self._products

    def products(self) -> List[str]:
        return list(self._products)

    def __len__(self) -> int:
        return len(self._products)
