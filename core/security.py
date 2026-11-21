"""M01 Core Kernel — security.

Purpose
-------
Security primitives: hashing, constant-time comparison, token generation,
secret masking, password strength, and HMAC signing.

Boundary
--------
* Cryptography utilities only. No business logic.

Code → tests/core/test_security.py · 🔒 locked (M01).
"""

from __future__ import annotations

import hashlib
import hmac
import re
import secrets


def hash_token(value: str) -> str:
    """Return the hex SHA-256 digest of a value."""
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def constant_time_compare(a: str, b: str) -> bool:
    return hmac.compare_digest(a.encode("utf-8"), b.encode("utf-8"))


def generate_token(length: int = 32) -> str:
    if length < 16:
        raise ValueError("SEC-0001: token length must be >= 16")
    return secrets.token_urlsafe(length)


def mask_secret(value: str, visible: int = 4) -> str:
    if not isinstance(value, str):
        raise ValueError("SEC-0002: value must be a string")
    if visible < 0:
        raise ValueError("SEC-0003: visible must be >= 0")
    if len(value) <= visible:
        return "*" * len(value)
    return ("*" * (len(value) - visible)) + value[-visible:]


def is_strong_password(password: str, min_length: int = 8) -> bool:
    if len(password) < min_length:
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    return True


def sign(value: str, key: str) -> str:
    return hmac.new(key.encode("utf-8"), value.encode("utf-8"), hashlib.sha256).hexdigest()


def verify_signature(value: str, signature: str, key: str) -> bool:
    return constant_time_compare(sign(value, key), signature)
