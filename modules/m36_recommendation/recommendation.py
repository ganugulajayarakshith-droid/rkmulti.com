"""M36 Recommendation — recommendation.

Purpose
-------
A scored product recommendation plus an engine that ranks products from a
customer's purchase patterns, optionally re-ranked by personalization.

Boundary
--------
* Recommendation ranking only. No ordering.

Code → tests/modules/m36_recommendation/test_recommendation.py · 🔒 locked (M36).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m02_business.business_line import BusinessLine
from modules.m31_commerce_brain.purchase_pattern import PurchasePattern


class Recommendation:
    """A product recommendation with a score and reason."""

    def __init__(
        self,
        customer_id: str,
        product: str,
        business_line: str,
        score: object,
        *,
        reason: str = "",
    ) -> None:
        if not customer_id.strip():
            raise ValueError("RC-0001: customer_id cannot be empty")
        if not product.strip():
            raise ValueError("RC-0002: product cannot be empty")
        try:
            score_dec = Decimal(str(score))
        except InvalidOperation as exc:
            raise ValueError(f"RC-0003: invalid score {score!r}") from exc
        if score_dec < 0:
            raise ValueError("RC-0004: score cannot be negative")
        self.customer_id = customer_id.strip()
        self.product = product.strip()
        self.business_line = BusinessLine.parse(business_line).value
        self.score = score_dec
        self.reason = reason

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "product": self.product,
            "business_line": self.business_line,
            "score": str(self.score),
            "reason": self.reason,
        }


class RecommendationEngine:
    """Ranks purchase patterns into recommendations."""

    def __init__(self, personalization: Optional[object] = None) -> None:
        self.personalization = personalization

    def recommend(self, patterns: List[PurchasePattern], *, limit: int = 10) -> List[Recommendation]:
        if limit < 0:
            raise ValueError("RC-0005: limit cannot be negative")
        recommendations: List[Recommendation] = []
        for pattern in patterns:
            if pattern.purchase_count == 0:
                continue
            score = (
                Decimal(pattern.purchase_count) * pattern.average_quantity
                if pattern.average_quantity > 0
                else Decimal(pattern.purchase_count)
            )
            recommendations.append(
                Recommendation(
                    pattern.customer_id,
                    pattern.product,
                    pattern.business_line,
                    score,
                    reason="frequently purchased",
                )
            )
        recommendations.sort(key=lambda r: r.score, reverse=True)
        if self.personalization is not None:
            recommendations = self.personalization.rerank(recommendations)
        return recommendations[:limit]
