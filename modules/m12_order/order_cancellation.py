"""M12 Order Management — order_cancellation.

Purpose
-------
Cancels an order with a reason and records cancellations.

Boundary
--------
* Cancellation data. Status set via order_status.

Code → tests/modules/m12_order/test_order_cancellation.py · 🔒 locked (M12).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import List, Optional

from modules.m12_order.order import Order


@dataclass
class CancellationRecord:
    order_id: str
    reason: str
    timestamp: float = field(default_factory=time.time)
    cancellation_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class OrderCancellation:
    def __init__(self) -> None:
        self.cancellations: List[CancellationRecord] = []

    def cancel(self, order: Order, reason: str = "") -> CancellationRecord:
        order.set_status("cancelled")
        record = CancellationRecord(order.order_id, reason)
        self.cancellations.append(record)
        return record

    def is_cancelled(self, order: Order) -> bool:
        return order.status == "cancelled"

    def __len__(self) -> int:
        return len(self.cancellations)
