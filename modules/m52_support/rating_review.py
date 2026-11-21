"""M52 Support — rating_review.

Purpose
-------
Customer rating (1–5) with optional review text.

Boundary
--------
* Rating validation + record only.

Code → tests/modules/m52_support/test_rating_review.py · 🔒 locked (M52).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict


class RatingReview:
    """A customer rating and review."""

    def __init__(self, customer_id: str, rating: int, *, review: str = "") -> None:
        if not customer_id.strip():
            raise ValueError("RVR-0001: customer_id cannot be empty")
        if not isinstance(rating, int) or isinstance(rating, bool):
            raise ValueError("RVR-0002: rating must be an integer")
        if rating < 1 or rating > 5:
            raise ValueError("RVR-0003: rating must be between 1 and 5")
        self.review_id = uuid.uuid4().hex
        self.customer_id = customer_id.strip()
        self.rating = rating
        self.review = review.strip()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "review_id": self.review_id,
            "customer_id": self.customer_id,
            "rating": self.rating,
            "review": self.review,
        }
