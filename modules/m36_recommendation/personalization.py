"""M36 Recommendation — personalization.

Purpose
-------
Re-ranks recommendations using customer preferences (favourite products,
dietary flags, language). Keeps personal data preference-driven.

Boundary
--------
* Preference-based re-ranking only.

Code → tests/modules/m36_recommendation/test_personalization.py · 🔒 locked (M36).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from modules.m36_recommendation.recommendation import Recommendation


class Personalization:
    """Customer preferences applied to recommendation scores."""

    def __init__(self, preferences: Optional[Dict[str, Dict[str, Any]]] = None) -> None:
        self._preferences: Dict[str, Dict[str, Any]] = {
            cid: dict(prefs) for cid, prefs in (preferences or {}).items()
        }

    def set_preferences(self, customer_id: str, preferences: Dict[str, Any]) -> None:
        if not customer_id.strip():
            raise ValueError("PZ-0001: customer_id cannot be empty")
        self._preferences[customer_id.strip()] = dict(preferences)

    def preference(self, customer_id: str, key: str, default: Any = None) -> Any:
        return self._preferences.get(customer_id, {}).get(key, default)

    def boost(self, recommendation: Recommendation) -> Decimal:
        favorites = self.preference(recommendation.customer_id, "favorite_products", [])
        if recommendation.product in favorites:
            return recommendation.score + Decimal("10")
        return recommendation.score

    def rerank(self, recommendations: List[Recommendation]) -> List[Recommendation]:
        for recommendation in recommendations:
            recommendation.score = self.boost(recommendation)
        recommendations.sort(key=lambda r: r.score, reverse=True)
        return recommendations
