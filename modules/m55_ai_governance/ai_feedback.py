"""M55 AI Governance — ai_feedback.

Purpose
-------
Collects user feedback (1–5 rating) and computes the average rating.

Boundary
--------
* Feedback aggregation only. No action taken here.

Code → tests/modules/m55_ai_governance/test_ai_feedback.py · 🔒 locked (M55).
"""

from __future__ import annotations

from typing import Any, Dict, List


class AiFeedback:
    """Collects and aggregates user feedback."""

    def __init__(self) -> None:
        self._ratings: List[int] = []
        self._comments: List[str] = []

    def submit(self, rating: int, *, comment: str = "") -> None:
        if not isinstance(rating, int) or isinstance(rating, bool):
            raise ValueError("AFB-0001: rating must be an integer")
        if rating < 1 or rating > 5:
            raise ValueError("AFB-0002: rating must be between 1 and 5")
        self._ratings.append(rating)
        self._comments.append(comment.strip())

    def average_rating(self) -> float:
        if not self._ratings:
            return 0.0
        return sum(self._ratings) / len(self._ratings)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "count": len(self._ratings),
            "average_rating": self.average_rating(),
            "ratings": list(self._ratings),
        }

    def __len__(self) -> int:
        return len(self._ratings)
