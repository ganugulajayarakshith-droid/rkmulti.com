"""M13 Billing — invoice_number.

Purpose
-------
Invoice number generation and validation.

Boundary
--------
* Numbering only.

Code → tests/modules/m13_billing/test_invoice_number.py · 🔒 locked (M13).
"""

from __future__ import annotations

import re


def generate_invoice_number(prefix: str, sequence: int) -> str:
    if not prefix.strip():
        raise ValueError("INVNO-0001: prefix cannot be empty")
    if sequence < 0:
        raise ValueError("INVNO-0002: sequence must be >= 0")
    return f"{prefix.strip().upper()}-{sequence:06d}"


_INVOICE_RE = re.compile(r"^[A-Z0-9]+-[0-9]{6}$")


def validate_invoice_number(number: str) -> bool:
    if not isinstance(number, str):
        return False
    return bool(_INVOICE_RE.match(number.strip().upper()))
