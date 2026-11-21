"""M35 Offers — campaign.

Purpose
-------
A named marketing campaign that groups offers for an audience within a
validity window.

Boundary
--------
* Campaign grouping only. Offer math lives in offer/offer_engine.

Code → tests/modules/m35_offers/test_campaign.py · 🔒 locked (M35).
"""

from __future__ import annotations

import datetime as dt
import uuid
from typing import Any, Dict, List, Optional, Union

from modules.m35_offers.audience import Audience
from modules.m35_offers.offer import Offer


class Campaign:
    """A grouping of offers targeting an audience."""

    def __init__(
        self,
        name: str,
        *,
        audience: Optional[Audience] = None,
        valid_from: Optional[dt.date] = None,
        valid_to: Optional[dt.date] = None,
        campaign_id: Optional[str] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("CP-0001: name cannot be empty")
        self.campaign_id = campaign_id or uuid.uuid4().hex
        self.name = name.strip()
        self.audience = audience
        self.valid_from = valid_from
        self.valid_to = valid_to
        self._offers: List[Offer] = []

    def add_offer(self, offer: Offer) -> None:
        if not isinstance(offer, Offer):
            raise TypeError("CP-0002: expected Offer")
        self._offers.append(offer)

    def offers(self) -> List[Offer]:
        return list(self._offers)

    def is_active(self, on: Optional[dt.date] = None) -> bool:
        today = on or dt.date.today()
        if self.valid_from and today < self.valid_from:
            return False
        if self.valid_to and today > self.valid_to:
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "campaign_id": self.campaign_id,
            "name": self.name,
            "valid_from": self.valid_from.isoformat() if self.valid_from else None,
            "valid_to": self.valid_to.isoformat() if self.valid_to else None,
            "offers": [offer.name for offer in self._offers],
        }
