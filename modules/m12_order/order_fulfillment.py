"""M12 Order Management — order_fulfillment.

Purpose
-------
Marks an order as fulfilled (ready) and tracks per-item fulfillment.

Boundary
--------
* Fulfillment status. No delivery logic (M20).

Code → tests/modules/m12_order/test_order_fulfillment.py · 🔒 locked (M12).
"""

from __future__ import annotations

from typing import Dict, List

from modules.m12_order.order import Order


class OrderFulfillment:
    def __init__(self) -> None:
        self._fulfilled: Dict[str, List[str]] = {}

    def fulfill_item(self, order: Order, item_id: str) -> None:
        if not any(i.item_id == item_id for i in order.items):
            raise ValueError("OF-0001: item not in order")
        self._fulfilled.setdefault(order.order_id, [])
        if item_id not in self._fulfilled[order.order_id]:
            self._fulfilled[order.order_id].append(item_id)

    def fulfilled_items(self, order_id: str) -> List[str]:
        return list(self._fulfilled.get(order_id, []))

    def is_fully_fulfilled(self, order: Order) -> bool:
        fulfilled = set(self._fulfilled.get(order.order_id, []))
        return all(i.item_id in fulfilled for i in order.items) and bool(order.items)

    def fulfill(self, order: Order) -> bool:
        for item in order.items:
            self.fulfill_item(order, item.item_id)
        order.set_status("ready")
        return True
