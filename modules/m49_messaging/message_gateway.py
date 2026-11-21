"""M49 Messaging — message_gateway.

Purpose
-------
Routes a message to the correct channel client (whatsapp / sms / push) and
records it in an outbound queue.

Boundary
--------
* Channel routing only. Rules/alerts logic lives in M48.

Code → tests/modules/m49_messaging/test_message_gateway.py · 🔒 locked (M49).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m49_messaging.message_queue import MessageQueue
from modules.m49_messaging.push_client import PushClient
from modules.m49_messaging.sms_client import SmsClient
from modules.m49_messaging.whatsapp_client import WhatsAppClient

_CHANNELS = {"whatsapp", "sms", "push"}


class MessageGateway:
    """Routes outbound messages by channel."""

    def __init__(
        self,
        *,
        whatsapp: Optional[WhatsAppClient] = None,
        sms: Optional[SmsClient] = None,
        push: Optional[PushClient] = None,
    ) -> None:
        self.whatsapp = whatsapp or WhatsAppClient()
        self.sms = sms or SmsClient()
        self.push = push or PushClient()
        self._queue = MessageQueue()

    def send(self, channel: str, to: str, message: str) -> Dict[str, Any]:
        if channel not in _CHANNELS:
            raise ValueError(f"MGW-0001: invalid channel {channel!r}")
        if channel == "whatsapp":
            record = self.whatsapp.send(to, message)
        elif channel == "sms":
            record = self.sms.send(to, message)
        else:
            record = self.push.send(to, message)
        self._queue.enqueue(record)
        return dict(record)

    def queued(self) -> List[Dict[str, Any]]:
        return self._queue.to_dict()["items"]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "whatsapp_sent": len(self.whatsapp),
            "sms_sent": len(self.sms),
            "push_sent": len(self.push),
            "queue": self.queued(),
        }

    def __len__(self) -> int:
        return len(self._queue)
