"""M01 Core Kernel — event_bus.

Purpose
-------
In-process publish/subscribe event bus. Every important action in the
platform is published as an event carrying a stable error-code namespace,
a request_id, and an immutable envelope. Modules communicate only through
this bus (modular monolith: no direct cross-module DB access).

Boundary
--------
* Transports events; it never inspects or transforms payloads.
* Synchronous, deterministic dispatch (easy to test and audit).
* Keeps a bounded in-memory history for audit/replay.
* Isolates handler failures so one bad subscriber cannot break the bus.

Code → tests/test_event_bus.py · Integration → audit log · 🔒 locked (M01).
"""

from __future__ import annotations

import threading
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional

# Stable error-code namespace for this module (INV-0042 style).
ERR_INVALID_EVENT_TYPE = "EVT-0001"
ERR_INVALID_HANDLER = "EVT-0002"
ERR_HANDLER_FAILED = "EVT-0003"
ERR_ALREADY_SUBSCRIBED = "EVT-0004"


class EventBusError(Exception):
    """Base exception carrying a stable error code."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


@dataclass(frozen=True)
class Event:
    """Immutable event envelope."""

    event_type: str
    payload: Dict[str, Any] = field(default_factory=dict)
    event_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    request_id: Optional[str] = None
    source: str = "unknown"
    timestamp: float = field(default_factory=time.time)


@dataclass
class EventRecord:
    """Audit record of a single dispatch."""

    event: Event
    delivered_to: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)


Handler = Callable[[Event], None]


class EventBus:
    """A thread-safe synchronous event bus with bounded audit history."""

    def __init__(self, max_history: int = 10_000) -> None:
        if max_history < 0:
            raise ValueError("max_history must be >= 0")
        self._subscribers: Dict[str, List[Handler]] = {}
        self._history: List[EventRecord] = []
        self._max_history = max_history
        self._lock = threading.RLock()

    # -- subscription ----------------------------------------------------
    def subscribe(self, event_type: str, handler: Handler) -> None:
        self._validate_event_type(event_type)
        if not callable(handler):
            raise EventBusError(ERR_INVALID_HANDLER, "handler must be callable")
        with self._lock:
            handlers = self._subscribers.setdefault(event_type, [])
            if handler in handlers:
                raise EventBusError(
                    ERR_ALREADY_SUBSCRIBED,
                    f"handler already subscribed to {event_type!r}",
                )
            handlers.append(handler)

    def unsubscribe(self, event_type: str, handler: Handler) -> bool:
        with self._lock:
            handlers = self._subscribers.get(event_type)
            if not handlers or handler not in handlers:
                return False
            handlers.remove(handler)
            if not handlers:
                del self._subscribers[event_type]
            return True

    def listener_count(self, event_type: Optional[str] = None) -> int:
        with self._lock:
            if event_type is None:
                return sum(len(h) for h in self._subscribers.values())
            return len(self._subscribers.get(event_type, []))

    def has_subscribers(self, event_type: str) -> bool:
        return self.listener_count(event_type) > 0

    # -- publishing ------------------------------------------------------
    def publish(
        self,
        event_type: str,
        payload: Optional[Dict[str, Any]] = None,
        *,
        request_id: Optional[str] = None,
        source: str = "unknown",
    ) -> Event:
        """Publish an event and dispatch synchronously to its subscribers."""
        self._validate_event_type(event_type)
        event = Event(
            event_type=event_type,
            payload=dict(payload or {}),
            request_id=request_id,
            source=source,
        )
        with self._lock:
            handlers = list(self._subscribers.get(event_type, []))
            record = EventRecord(event=event)
            for handler in handlers:
                try:
                    handler(event)
                    record.delivered_to.append(
                        getattr(handler, "__name__", repr(handler))
                    )
                except Exception as exc:  # noqa: BLE001 - isolate failures
                    record.errors.append(f"{type(exc).__name__}: {exc}")
            self._append_history(record)
        return event

    # `emit` is a convenience alias used across modules.
    emit = publish

    # -- history / audit -------------------------------------------------
    def history(self, event_type: Optional[str] = None) -> List[EventRecord]:
        with self._lock:
            if event_type is None:
                return list(self._history)
            return [r for r in self._history if r.event.event_type == event_type]

    def clear_history(self) -> None:
        with self._lock:
            self._history.clear()

    def __len__(self) -> int:
        return len(self._history)

    # -- internals -------------------------------------------------------
    @staticmethod
    def _validate_event_type(event_type: str) -> None:
        if not isinstance(event_type, str) or not event_type.strip():
            raise EventBusError(
                ERR_INVALID_EVENT_TYPE, "event_type must be a non-empty string"
            )

    def _append_history(self, record: EventRecord) -> None:
        if self._max_history == 0:
            return
        self._history.append(record)
        if len(self._history) > self._max_history:
            self._history = self._history[-self._max_history :]

