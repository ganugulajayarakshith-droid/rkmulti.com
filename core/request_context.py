"""M01 Core Kernel — request_context.

Purpose
-------
Per-request context (request_id, user_id, business_line, trace_id) backed
by ``contextvars`` so values stay isolated across concurrent tasks.

Boundary
--------
* Context plumbing only. No business logic.

Code → tests/core/test_request_context.py · 🔒 locked (M01).
"""

from __future__ import annotations

import contextlib
import contextvars
import uuid
from typing import Any, Dict, Iterator, Optional

_request_id: contextvars.ContextVar[Optional[str]] = contextvars.ContextVar("request_id", default=None)
_user_id: contextvars.ContextVar[Optional[str]] = contextvars.ContextVar("user_id", default=None)
_business_line: contextvars.ContextVar[Optional[str]] = contextvars.ContextVar("business_line", default=None)
_trace_id: contextvars.ContextVar[Optional[str]] = contextvars.ContextVar("trace_id", default=None)


class RequestContext:
    @staticmethod
    def set(
        request_id: Optional[str] = None,
        user_id: Optional[str] = None,
        business_line: Optional[str] = None,
        trace_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        tokens = {
            "request_id": _request_id.set(request_id or uuid.uuid4().hex),
            "user_id": _user_id.set(user_id),
            "business_line": _business_line.set(business_line),
            "trace_id": _trace_id.set(trace_id or request_id or uuid.uuid4().hex),
        }
        return tokens

    @staticmethod
    def get_request_id() -> Optional[str]:
        return _request_id.get()

    @staticmethod
    def get_user_id() -> Optional[str]:
        return _user_id.get()

    @staticmethod
    def get_business_line() -> Optional[str]:
        return _business_line.get()

    @staticmethod
    def get_trace_id() -> Optional[str]:
        return _trace_id.get()

    @staticmethod
    def snapshot() -> Dict[str, Optional[str]]:
        return {
            "request_id": _request_id.get(),
            "user_id": _user_id.get(),
            "business_line": _business_line.get(),
            "trace_id": _trace_id.get(),
        }

    @staticmethod
    def reset(tokens: Dict[str, Any]) -> None:
        _request_id.reset(tokens["request_id"])
        _user_id.reset(tokens["user_id"])
        _business_line.reset(tokens["business_line"])
        _trace_id.reset(tokens["trace_id"])

    @staticmethod
    def clear() -> None:
        _request_id.set(None)
        _user_id.set(None)
        _business_line.set(None)
        _trace_id.set(None)


@contextlib.contextmanager
def request_scope(
    request_id: Optional[str] = None,
    user_id: Optional[str] = None,
    business_line: Optional[str] = None,
    trace_id: Optional[str] = None,
) -> Iterator[Dict[str, Optional[str]]]:
    tokens = RequestContext.set(
        request_id=request_id,
        user_id=user_id,
        business_line=business_line,
        trace_id=trace_id,
    )
    try:
        yield RequestContext.snapshot()
    finally:
        RequestContext.reset(tokens)
