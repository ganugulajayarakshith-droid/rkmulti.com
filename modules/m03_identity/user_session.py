"""M03 Identity & Access — user_session.

Purpose
-------
Authenticated session value object: session id, user id, token, and
expiry tracking.

Boundary
--------
* Session data + expiry logic only. Token generation lives elsewhere.

Code → tests/modules/m03_identity/test_user_session.py · 🔒 locked (M03).
"""

from __future__ import annotations

import time
import uuid
from typing import Any, Dict, Optional


class UserSession:
    def __init__(
        self,
        session_id: Optional[str],
        user_id: str,
        *,
        token: Optional[str] = None,
        created_at: Optional[float] = None,
        expires_at: Optional[float] = None,
    ) -> None:
        if not user_id.strip():
            raise ValueError("SES-0001: user_id cannot be empty")
        self.session_id = session_id or uuid.uuid4().hex
        self.user_id = user_id.strip()
        self.token = token
        self.created_at = created_at if created_at is not None else time.time()
        self.expires_at = expires_at
        self.revoked = False

    def is_expired(self, now: Optional[float] = None) -> bool:
        if self.revoked:
            return True
        if self.expires_at is None:
            return False
        current = time.time() if now is None else now
        return current >= self.expires_at

    def remaining_seconds(self, now: Optional[float] = None) -> Optional[float]:
        if self.expires_at is None:
            return None
        current = time.time() if now is None else now
        return max(0.0, self.expires_at - current)

    def revoke(self) -> None:
        self.revoked = True

    @property
    def is_active(self) -> bool:
        return not self.is_expired()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "session_id": self.session_id,
            "user_id": self.user_id,
            "created_at": self.created_at,
            "expires_at": self.expires_at,
            "revoked": self.revoked,
        }
