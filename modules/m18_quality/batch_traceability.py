"""M18 Quality & Food Safety — batch_traceability.

Purpose
-------
Links a production batch to the customers/orders that received it.

Boundary
--------
* Traceability data.

Code → tests/modules/m18_quality/test_batch_traceability.py · 🔒 locked (M18).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class TraceLink:
    batch_id: str
    customer_id: str
    order_id: str


class BatchTraceability:
    def __init__(self) -> None:
        self.links: List[TraceLink] = []

    def link(self, batch_id: str, customer_id: str, order_id: str) -> TraceLink:
        link = TraceLink(batch_id, customer_id, order_id)
        self.links.append(link)
        return link

    def trace_batch(self, batch_id: str) -> List[TraceLink]:
        return [l for l in self.links if l.batch_id == batch_id]

    def trace_customer(self, customer_id: str) -> List[str]:
        return sorted({l.batch_id for l in self.links if l.customer_id == customer_id})

    def __len__(self) -> int:
        return len(self.links)
