"""M09 Inventory — stock_transfer.

Purpose
-------
Transfers stock between locations (shop, godown, cold storage, plant).

Boundary
--------
* Transfer ledger. Quantity uses Decimal.

Code → tests/modules/m09_inventory/test_stock_transfer.py · 🔒 locked (M09).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from decimal import Decimal
from typing import List


@dataclass
class TransferRecord:
    product_id: str
    quantity: Decimal
    from_location: str
    to_location: str
    timestamp: float = field(default_factory=time.time)
    transfer_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class StockTransfer:
    def __init__(self) -> None:
        self.transfers: List[TransferRecord] = []

    def transfer(self, product_id: str, quantity: object, from_location: str, to_location: str) -> TransferRecord:
        value = Decimal(str(quantity))
        if value <= 0:
            raise ValueError("TRF-0001: quantity must be > 0")
        if from_location == to_location:
            raise ValueError("TRF-0002: locations must differ")
        record = TransferRecord(product_id, value, from_location, to_location)
        self.transfers.append(record)
        return record

    def transfers_for(self, product_id: str) -> List[TransferRecord]:
        return [t for t in self.transfers if t.product_id == product_id]

    def total_transferred(self, product_id: str) -> Decimal:
        return sum((t.quantity for t in self.transfers_for(product_id)), Decimal("0"))

    def __len__(self) -> int:
        return len(self.transfers)
