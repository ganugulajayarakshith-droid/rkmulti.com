"""M63 Multi-Branch Analytics — branch_metric.

Purpose
-------
A single numeric metric for a branch and a set of metrics keyed by name.

Boundary
--------
* Reference data + light validation. Numbers use Decimal.

Code → tests/modules/m63_multi_branch_analytics/test_branch_metric.py · 🔒 locked (M63).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any, Dict, List


@dataclass
class BranchMetric:
    name: str
    value: Decimal


class BranchMetricSet:
    def __init__(self, branch_code: str) -> None:
        if not branch_code.strip():
            raise ValueError("BRM-0001: branch_code cannot be empty")
        self.branch_code = branch_code.strip()
        self._metrics: Dict[str, Decimal] = {}

    def set(self, name: str, value: object) -> Decimal:
        if not name.strip():
            raise ValueError("BRM-0002: metric name cannot be empty")
        value_dec = Decimal(str(value))
        if value_dec < 0:
            raise ValueError("BRM-0003: metric value cannot be negative")
        self._metrics[name.strip()] = value_dec
        return value_dec

    def get(self, name: str) -> Decimal:
        return self._metrics.get(name.strip(), Decimal("0"))

    def metric_names(self) -> List[str]:
        return sorted(self._metrics)

    def values(self) -> Dict[str, Decimal]:
        return dict(self._metrics)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "branch_code": self.branch_code,
            "metrics": {name: str(value) for name, value in self._metrics.items()},
        }
