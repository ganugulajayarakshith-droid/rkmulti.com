"""Minimal, dependency-free JWT (HS256) helpers.

Purpose
-------
Create and verify compact JSON Web Tokens for API authentication using the
platform's configured ``JWT_SECRET_KEY``. Implemented with the standard library
(``hmac`` + ``hashlib`` + base64url + ``json``) so no extra package is required,
and strictly limited to HS256 (HMAC-SHA256) by default.

Boundary
--------
* Cryptography only. No user/session lookup and no FastAPI imports.

Code → tests/core/test_jwt.py (Phase 4).
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time
from typing import Any, Dict, Optional


class JWTError(ValueError):
    """Raised for malformed, invalid, or expired tokens."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(value: str) -> bytes:
    padding = "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(value + padding)


def _sign(signing_input: str, secret: str) -> str:
    digest = hmac.new(secret.encode("utf-8"), signing_input.encode("utf-8"), hashlib.sha256).digest()
    return _b64url_encode(digest)


def create_token(
    payload: Dict[str, Any],
    secret: str,
    *,
    algorithm: str = "HS256",
    expires_in_seconds: Optional[int] = 3600,
    now: Optional[float] = None,
) -> str:
    """Create a signed JWT string from ``payload``."""
    if algorithm != "HS256":
        raise JWTError("JWT-0001", f"unsupported algorithm {algorithm!r}")
    if not secret:
        raise JWTError("JWT-0002", "JWT secret key is empty")

    header = {"alg": algorithm, "typ": "JWT"}
    body = dict(payload)
    if "exp" not in body and expires_in_seconds is not None:
        body["exp"] = int((now if now is not None else time.time()) + expires_in_seconds)

    signing_input = (
        _b64url_encode(json.dumps(header, separators=(",", ":")).encode("utf-8"))
        + "."
        + _b64url_encode(json.dumps(body, separators=(",", ":")).encode("utf-8"))
    )
    return signing_input + "." + _sign(signing_input, secret)


def decode_token(
    token: str,
    secret: str,
    *,
    algorithm: str = "HS256",
    verify_exp: bool = True,
    now: Optional[float] = None,
) -> Dict[str, Any]:
    """Verify and decode a JWT string, returning its payload."""
    if algorithm != "HS256":
        raise JWTError("JWT-0001", f"unsupported algorithm {algorithm!r}")
    if not secret:
        raise JWTError("JWT-0002", "JWT secret key is empty")

    parts = token.split(".")
    if len(parts) != 3:
        raise JWTError("JWT-0003", "malformed token")

    signing_input = parts[0] + "." + parts[1]
    expected = _sign(signing_input, secret)
    if not hmac.compare_digest(expected, parts[2]):
        raise JWTError("JWT-0004", "invalid signature")

    try:
        header = json.loads(_b64url_decode(parts[0]))
        body = json.loads(_b64url_decode(parts[1]))
    except (ValueError, TypeError) as exc:
        raise JWTError("JWT-0003", "malformed token") from exc

    if header.get("alg") != algorithm:
        raise JWTError("JWT-0005", f"unexpected algorithm {header.get('alg')!r}")

    if verify_exp and "exp" in body:
        if int(body["exp"]) <= (now if now is not None else time.time()):
            raise JWTError("JWT-0006", "token expired")
    return body


def create_access_token(
    subject: str,
    *,
    secret: str,
    algorithm: str = "HS256",
    expires_in_seconds: int = 3600,
    extra: Optional[Dict[str, Any]] = None,
    now: Optional[float] = None,
) -> str:
    """Create an access token for ``subject`` (typically a user id)."""
    payload: Dict[str, Any] = {"sub": subject}
    if extra:
        payload.update(extra)
    return create_token(
        payload,
        secret,
        algorithm=algorithm,
        expires_in_seconds=expires_in_seconds,
        now=now,
    )


def decode_access_token(token: str, *, secret: str, algorithm: str = "HS256") -> Dict[str, Any]:
    """Verify and decode an access token."""
    return decode_token(token, secret, algorithm=algorithm)
