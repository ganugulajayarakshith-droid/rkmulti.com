"""M06 Search & Discovery — search_analytics.

Purpose
-------
Aggregates search metrics: query volume, zero-result queries, click-
through, top queries, and business-line breakdown for discovery tuning.

Boundary
--------
* In-memory aggregation. No persistence.
* Read-only reporting over recorded events.

Code → tests/modules/m06_search/test_search_analytics.py · 🔒 locked (M06).
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class SearchEvent:
    query: str
    results_count: int = 0
    user_id: Optional[str] = None
    business_line: Optional[str] = None
    request_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    timestamp: float = field(default_factory=time.time)
    clicked_product_id: Optional[str] = None


class SearchAnalytics:
    """Search metrics aggregator."""

    def __init__(self, max_events: int = 100_000) -> None:
        if max_events < 0:
            raise ValueError("SA-0001: max_events must be >= 0")
        self._max_events = max_events
        self._events: List[SearchEvent] = []
        self._query_counts: Dict[str, int] = {}
        self._zero_result: Dict[str, int] = {}
        self._clicks: Dict[str, int] = {}
        self._business_lines: Dict[str, int] = {}
        self._total_queries = 0
        self._total_results = 0

    def record_query(
        self,
        query: str,
        results_count: int = 0,
        user_id: Optional[str] = None,
        business_line: Optional[str] = None,
        request_id: Optional[str] = None,
    ) -> SearchEvent:
        q = query.strip()
        if not q:
            raise ValueError("SA-0002: query cannot be empty")
        if results_count < 0:
            raise ValueError("SA-0003: results_count must be >= 0")
        event = SearchEvent(
            query=q,
            results_count=results_count,
            user_id=user_id,
            business_line=business_line,
            request_id=request_id or uuid.uuid4().hex,
        )
        self._append(event)
        self._query_counts[q] = self._query_counts.get(q, 0) + 1
        self._total_queries += 1
        self._total_results += results_count
        if results_count == 0:
            self._zero_result[q] = self._zero_result.get(q, 0) + 1
        if business_line:
            self._business_lines[business_line] = (
                self._business_lines.get(business_line, 0) + 1
            )
        return event

    def record_click(
        self,
        query: str,
        product_id: str,
        user_id: Optional[str] = None,
    ) -> SearchEvent:
        q = query.strip()
        if not q or not product_id:
            raise ValueError("SA-0004: query and product_id are required")
        event = SearchEvent(
            query=q,
            user_id=user_id,
            clicked_product_id=product_id,
        )
        self._append(event)
        self._clicks[q] = self._clicks.get(q, 0) + 1
        return event

    def _append(self, event: SearchEvent) -> None:
        self._events.append(event)
        if len(self._events) > self._max_events:
            self._events = self._events[-self._max_events :]

    # -- reporting -------------------------------------------------------
    def total_queries(self) -> int:
        return self._total_queries

    def total_clicks(self) -> int:
        return sum(self._clicks.values())

    def total_events(self) -> int:
        return len(self._events)

    def top_queries(self, limit: int = 10) -> List[Tuple[str, int]]:
        return self._rank(self._query_counts, limit)

    def zero_result_queries(self, limit: int = 10) -> List[Tuple[str, int]]:
        return self._rank(self._zero_result, limit)

    def zero_result_rate(self) -> float:
        if self._total_queries == 0:
            return 0.0
        return sum(self._zero_result.values()) / self._total_queries

    def avg_results_per_query(self) -> float:
        if self._total_queries == 0:
            return 0.0
        return self._total_results / self._total_queries

    def click_through_rate(self) -> float:
        if self._total_queries == 0:
            return 0.0
        return self.total_clicks() / self._total_queries

    def business_line_breakdown(self) -> Dict[str, int]:
        return dict(self._business_lines)

    def trending_queries(
        self, limit: int = 10, window_seconds: float = 3600.0
    ) -> List[Tuple[str, int]]:
        if limit < 0:
            raise ValueError("SA-0005: limit must be >= 0")
        if window_seconds < 0:
            raise ValueError("SA-0006: window_seconds must be >= 0")
        cutoff = time.time() - window_seconds
        counts: Dict[str, int] = {}
        for event in self._events:
            if event.timestamp >= cutoff:
                counts[event.query] = counts.get(event.query, 0) + 1
        return self._rank(counts, limit)

    @staticmethod
    def _rank(counts: Dict[str, int], limit: int) -> List[Tuple[str, int]]:
        if limit < 0:
            raise ValueError("SA-0007: limit must be >= 0")
        return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
