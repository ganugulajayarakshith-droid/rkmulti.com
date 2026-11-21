"""M02 Business Management — gst_profile.

Purpose
-------
GST registration details: GSTIN (with checksum validation), state code,
registration type, and default CGST/SGST/IGST rates.

Boundary
--------
* Reference data + validation. Tax calculation lives in M13/M40.
* Money/tax rates use Decimal.

Code → tests/modules/m02_business/test_gst_profile.py · 🔒 locked (M02).
"""

from __future__ import annotations

import re
from decimal import Decimal
from typing import Any, Dict, Optional

_GSTIN_RE = re.compile(r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][0-9A-Z]Z[0-9A-Z]$")
_CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

_VALID_TYPES = {"regular", "composition", "unregistered", "consumer", "sez", "overseas"}


def gstin_check_digit(gstin14: str) -> str:
    """Compute the 15th check character for the first 14 GSTIN chars."""
    if len(gstin14) != 14:
        raise ValueError("GST-0001: GSTIN prefix must be 14 characters")
    factor = 2
    total = 0
    for ch in gstin14.upper():
        value = _CHARS.index(ch)
        add = value * factor
        total += (add // 36) + (add % 36)
        factor = 1 if factor == 2 else 2
    return _CHARS[(36 - (total % 36)) % 36]


def validate_gstin(gstin: str) -> bool:
    """True for a structurally valid GSTIN with a correct check digit."""
    if not isinstance(gstin, str):
        return False
    gstin = gstin.strip().upper()
    if len(gstin) != 15 or not _GSTIN_RE.match(gstin):
        return False
    return gstin[14] == gstin_check_digit(gstin[:14])


class GstProfile:
    def __init__(
        self,
        gstin: str,
        *,
        legal_name: Optional[str] = None,
        registration_type: str = "regular",
        cgst_rate: Decimal = Decimal("9"),
        sgst_rate: Decimal = Decimal("9"),
        igst_rate: Decimal = Decimal("18"),
    ) -> None:
        gstin = gstin.strip().upper()
        if not validate_gstin(gstin):
            raise ValueError(f"GST-0002: invalid GSTIN {gstin!r}")
        if registration_type not in _VALID_TYPES:
            raise ValueError(f"GST-0003: invalid registration_type {registration_type!r}")
        self.gstin = gstin
        self.legal_name = legal_name.strip() if legal_name else None
        self.registration_type = registration_type
        self.cgst_rate = Decimal(cgst_rate)
        self.sgst_rate = Decimal(sgst_rate)
        self.igst_rate = Decimal(igst_rate)

    @property
    def state_code(self) -> str:
        return self.gstin[:2]

    @property
    def pan(self) -> str:
        return self.gstin[2:12]

    @property
    def is_composition(self) -> bool:
        return self.registration_type == "composition"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "gstin": self.gstin,
            "legal_name": self.legal_name,
            "registration_type": self.registration_type,
            "state_code": self.state_code,
            "pan": self.pan,
            "cgst_rate": str(self.cgst_rate),
            "sgst_rate": str(self.sgst_rate),
            "igst_rate": str(self.igst_rate),
        }
