"""M30 WhatsApp Operations — whatsapp_contact.

Purpose
-------
A WhatsApp contact with opt-in consent status.

Boundary
--------
* Contact data only.

Code → tests/modules/m30_whatsapp/test_whatsapp_contact.py · 🔒 locked (M30).
"""

from __future__ import annotations

from typing import Any, Dict, Optional


class WhatsAppContact:
    def __init__(self, phone: str, name: str = "", *, opt_in: bool = True, status: str = "active") -> None:
        if not phone.strip():
            raise ValueError("WC-0001: phone cannot be empty")
        self.phone = phone.strip()
        self.name = name.strip()
        self.opt_in = opt_in
        self.status = status

    @property
    def can_message(self) -> bool:
        return self.opt_in and self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "phone": self.phone,
            "name": self.name,
            "opt_in": self.opt_in,
            "status": self.status,
        }
