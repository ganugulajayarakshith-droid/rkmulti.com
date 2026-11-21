"""M04 Customer Management — customer_preference.

Purpose
-------
Customer communication and notification preferences (consent-aware).

Boundary
--------
* Reference data only. Message delivery lives in M48/M49.

Code → tests/modules/m04_customer/test_customer_preference.py · 🔒 locked (M04).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

_VALID_CHANNELS = {"whatsapp", "sms", "voice", "app", "none"}


class CustomerPreference:
    def __init__(
        self,
        customer_id: str,
        *,
        language: str = "en",
        communication_channel: str = "whatsapp",
        notify_order_updates: bool = True,
        notify_promotions: bool = False,
        dietary_preferences: Optional[List[str]] = None,
    ) -> None:
        if not customer_id.strip():
            raise ValueError("PREF-0001: customer_id cannot be empty")
        if communication_channel not in _VALID_CHANNELS:
            raise ValueError(f"PREF-0002: invalid channel {communication_channel!r}")
        self.customer_id = customer_id.strip()
        self.language = language
        self.communication_channel = communication_channel
        self.notify_order_updates = notify_order_updates
        self.notify_promotions = notify_promotions
        self.dietary_preferences = list(dietary_preferences or [])

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "language": self.language,
            "communication_channel": self.communication_channel,
            "notify_order_updates": self.notify_order_updates,
            "notify_promotions": self.notify_promotions,
            "dietary_preferences": list(self.dietary_preferences),
        }
