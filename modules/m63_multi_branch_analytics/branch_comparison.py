"""M63 Multi-Branch Analytics — branch_comparison.

Purpose
-------
Compares branches on a single metric: summary (total/average/best/worst) and
ranking. Reuses M54 InsightGenerator for the summary.

Boundary
--------
* Comparison + ranking. Numbers use Decimal.

Code → tests/modules/m63_multi_branch_analytics/test_branch_comparison.py · 🔒 locked (M63).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List

from modules.m54_copilot.insight_generator import InsightGenerator


class BranchComparison:
    def __init__(self) -> None:
        self._insights = InsightGenerator()

    def compare(self, metric_name: str, branch_values: Dict[str, object]) -> Dict[str, Any]:
        if not branch_values:
            raise ValueError("BCP-0001: branch_values cannot be empty")
        ranking = sorted(branch_values, key=lambda branch: Decimal(str(branch_values[branch])), reverse=True)
        summary = self._insights.generate(branch_values)
        return {
            "metric": metric_name.strip() or "metric",
            "summary": summary,
            "ranking": ranking,
            "best": ranking[0],
            "worst": ranking[-1],
        }

    def rank(self, metric_name: str, branch_values: Dict[str, object]) -> List[str]:
        return self.compare(metric_name, branch_values)["ranking"]
