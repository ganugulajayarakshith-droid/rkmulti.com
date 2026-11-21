"""M01 Core Kernel — validator.

Purpose
-------
Reusable validation primitives returning normalised values or raising
``ValidationError`` with a stable error code.

Boundary
--------
* Pure validation helpers. No business logic.

Code → tests/core/test_validator.py · 🔒 locked (M01).
"""

from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation
from typing import Any, List, Optional, Sequence

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_PHONE_RE = re.compile(r"^\+?[0-9][0-9 \-]{6,14}[0-9]$")


class ValidationError(ValueError):
    def __init__(self, code: str, message: str, field: Optional[str] = None) -> None:
        self.code = code
        self.message = message
        self.field = field
        prefix = f"{field}: " if field else ""
        super().__init__(f"{code}: {prefix}{message}")


def require(condition: bool, message: str, *, code: str = "VAL-0001", field: Optional[str] = None) -> None:
    if not condition:
        raise ValidationError(code, message, field)


def validate_string(value: Any, *, field: str, min_length: int = 1, max_length: Optional[int] = None, pattern: Optional[str] = None) -> str:
    if not isinstance(value, str):
        raise ValidationError("VAL-0002", "must be a string", field)
    text = value.strip()
    if len(text) < min_length:
        raise ValidationError("VAL-0003", f"length must be >= {min_length}", field)
    if max_length is not None and len(text) > max_length:
        raise ValidationError("VAL-0004", f"length must be <= {max_length}", field)
    if pattern and not re.match(pattern, text):
        raise ValidationError("VAL-0005", "does not match required pattern", field)
    return text


def validate_int(value: Any, *, field: str, minimum: Optional[int] = None, maximum: Optional[int] = None) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValidationError("VAL-0006", "must be an integer", field)
    if minimum is not None and value < minimum:
        raise ValidationError("VAL-0007", f"must be >= {minimum}", field)
    if maximum is not None and value > maximum:
        raise ValidationError("VAL-0008", f"must be <= {maximum}", field)
    return value


def validate_decimal(value: Any, *, field: str, minimum: Optional[Decimal] = None, maximum: Optional[Decimal] = None) -> Decimal:
    try:
        decimal = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise ValidationError("VAL-0009", "must be a decimal number", field) from None
    if minimum is not None and decimal < minimum:
        raise ValidationError("VAL-0010", f"must be >= {minimum}", field)
    if maximum is not None and decimal > maximum:
        raise ValidationError("VAL-0011", f"must be <= {maximum}", field)
    return decimal


def validate_choice(value: Any, choices: Sequence[Any], *, field: str) -> Any:
    if value not in choices:
        raise ValidationError("VAL-0012", f"must be one of {list(choices)!r}", field)
    return value


def validate_email(value: Any, *, field: str) -> str:
    text = validate_string(value, field=field)
    if not _EMAIL_RE.match(text):
        raise ValidationError("VAL-0013", "is not a valid email", field)
    return text


def validate_phone(value: Any, *, field: str) -> str:
    text = validate_string(value, field=field)
    if not _PHONE_RE.match(text):
        raise ValidationError("VAL-0014", "is not a valid phone number", field)
    return text
