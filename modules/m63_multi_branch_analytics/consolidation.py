"""M63 Multi-Branch Analytics — consolidation.

Purpose
-------
Consolidates per-branch metric sets into Head Office totals.

Boundary
--------
* Aggregation only. Numbers use Decimal.

Code → tests/modules/m63_multi_branch_analytics/test_consolidation.py · 🔒 locked (M63).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, List

from modules.m63_multi_branch_analytics.branch_metric import BranchMetricSet


class Consolidation:
    def __init__(self) -> None:
        self._sets: Dict[str, BranchMetricSet] = {}

    def add(self, metric_set: BranchMetricSet) -> None:
        if metric_set.branch_code in self._sets:
            raise ValueError(f"CNS-0001: branch already present {metric_set.branch_code!r}")
        self._sets[metric_set.branch_code] = metric_set

    def total_for(self, metric_name: str) -> Decimal:
        return sum((metric_set.get(metric_name) for metric_set in self._sets.values()), Decimal("0"))

    def totals(self) -> Dict[str, Decimal]:
        names: set = set()
        for metric_set in self._sets.values():
            names.update(metric_set.metric_names())
        return {name: self.total_for(name) for name in sorted(names)}

    def branch_values(self, metric_name: str) -> Dict[str, Decimal]:
        return {branch: metric_set.get(metric_name) for branch, metric_set in self._sets.items()}

    def branches(self) -> List[str]:
        return sorted(self._sets)

    def __len__(self) -> int:
        return len(self._sets)
