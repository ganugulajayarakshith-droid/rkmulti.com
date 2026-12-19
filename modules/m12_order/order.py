"""M12 Order Management — order.

Purpose
-------
An order: customer, line items, status, and total.

Boundary
--------
* Data + totals. Money uses Decimal.

Code → tests/modules/m12_order/test_order.py · 🔒 locked (M12).
"""

from __future__ import annotations

import time
import uuid
from decimal import Decimal
from typing import List, Optional

from modules.m12_order.order_item import OrderItem
from modules.m12_order.order_status import OrderStatus


class Order:
    def __init__(
        self,
        order_id: Optional[str],
        customer_id: str,
        *,
        items: Optional[List[OrderItem]] = None,
        status: str = "draft",
        business_line: Optional[str] = None,
        payment_method: str = "cod",
        payment_status: str = "pending",
        payment_reference: Optional[str] = None,
        restaurant_id: Optional[str] = None,
        delivery_address_id: Optional[str] = None,
        delivery_address_text: Optional[str] = None,
        created_at: Optional[float] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("ORD-0001: customer_id cannot be empty")
        self.order_id = order_id or uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.status = OrderStatus.parse(status).value
        self.business_line = business_line
        self.payment_method = payment_method.strip().lower()
        self.payment_status = payment_status.strip().lower()
        self.payment_reference = payment_reference
        self.restaurant_id = restaurant_id.strip() if restaurant_id else None
        self.delivery_address_id = delivery_address_id
        self.delivery_address_text = delivery_address_text
        self.items: List[OrderItem] = []
        for item in items or []:
            self.add_item(item)
        self.created_at = created_at if created_at is not None else time.time()

    def add_item(self, item: OrderItem) -> None:
        self.items.append(item)

    def total(self) -> Decimal:
        return sum((i.amount for i in self.items), Decimal("0")).quantize(Decimal("0.01"))

    def set_status(self, status: str) -> None:
        self.status = OrderStatus.parse(status).value

    @property
    def item_count(self) -> int:
        return len(self.items)

    def to_dict(self) -> dict:
        return {
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "status": self.status,
            "business_line": self.business_line,
            "payment_method": self.payment_method,
            "payment_status": self.payment_status,
            "payment_reference": self.payment_reference,
            "restaurant_id": self.restaurant_id,
            "delivery_address_id": self.delivery_address_id,
            "delivery_address_text": self.delivery_address_text,
            "total": str(self.total()),
            "item_count": self.item_count,
            "created_at": self.created_at,
        }
