"""M12 Order Management — substitution.

Purpose
-------
Substitutes one product for another in an order and records the change.

Boundary
--------
* Substitution data.

Code → tests/modules/m12_order/test_substitution.py · 🔒 locked (M12).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import List

from modules.m12_order.order import Order
from modules.m12_order.order_item import OrderItem


@dataclass
class SubstitutionRecord:
    order_id: str
    original_product_id: str
    substitute_product_id: str
    timestamp: float = field(default_factory=time.time)
    substitution_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class Substitution:
    def __init__(self) -> None:
        self.substitutions: List[SubstitutionRecord] = []

    def substitute(
        self,
        order: Order,
        original_product_id: str,
        substitute: OrderItem,
    ) -> SubstitutionRecord:
        for item in order.items:
            if item.product_id == original_product_id:
                item.product_id = substitute.product_id
                item.rate = substitute.rate
                item.amount = (item.quantity * substitute.rate).quantize(item.amount)
                break
        else:
            raise ValueError(f"SUB-0001: product {original_product_id!r} not in order")
        record = SubstitutionRecord(order.order_id, original_product_id, substitute.product_id)
        self.substitutions.append(record)
        return record

    def __len__(self) -> int:
        return len(self.substitutions)
