"""M49 Messaging — message_retry.

Purpose
-------
Retry policy for failed outbound messages: attempt tracking, backoff delay,
and retry eligibility.

Boundary
--------
* Retry policy math only. No sending (see message_gateway).

Code → tests/modules/m49_messaging/test_message_retry.py · 🔒 locked (M49).
"""

from __future__ import annotations

from typing import Any, Dict


class MessageRetry:
    """Tracks retry attempts for failed messages."""

    def __init__(self, max_attempts: int = 3, backoff_seconds: int = 60) -> None:
        if max_attempts < 1:
            raise ValueError("MRY-0001: max_attempts must be positive")
        if backoff_seconds < 0:
            raise ValueError("MRY-0002: backoff_seconds cannot be negative")
        self.max_attempts = max_attempts
        self.backoff_seconds = backoff_seconds
        self._attempts: Dict[str, int] = {}

    def record_failure(self, message_id: str) -> None:
        self._attempts[message_id] = self._attempts.get(message_id, 0) + 1

    def attempts(self, message_id: str) -> int:
        return self._attempts.get(message_id, 0)

    def should_retry(self, message_id: str) -> bool:
        return self.attempts(message_id) < self.max_attempts

    def next_delay(self, message_id: str) -> int:
        return self.attempts(message_id) * self.backoff_seconds

    def reset(self, message_id: str) -> None:
        self._attempts.pop(message_id, None)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "max_attempts": self.max_attempts,
            "backoff_seconds": self.backoff_seconds,
            "attempts": dict(self._attempts),
        }

    def __len__(self) -> int:
        return len(self._attempts)
