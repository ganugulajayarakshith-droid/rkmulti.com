"""M05 Product Catalog — product_barcode.

Purpose
-------
Value object + pure functions for the retail barcodes used in kirana
packaged goods: EAN-13 and UPC-A. Validation, check-digit computation,
and UPC-A <-> EAN-13 conversion.

Boundary
--------
* Data/reference only (M05 rule). Stock, price, and tax logic live in
  M09 / M07 / M13 respectively.
* No I/O; deterministic and side-effect free.

Code → tests/test_product_barcode.py · 🔒 locked (M05).
"""

from __future__ import annotations

from enum import Enum
from typing import Optional


class BarcodeError(ValueError):
    """Barcode validation error with a stable error code."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


class BarcodeType(str, Enum):
    EAN13 = "ean13"
    UPCA = "upca"


def _digits_only(code: str) -> str:
    return "".join(ch for ch in code if ch.isdigit())


def _check_digit(digits12: str) -> int:
    """EAN-13/UPC-A mod-10 check digit for exactly 12 digits."""
    if len(digits12) != 12 or not digits12.isdigit():
        raise BarcodeError("BC-0001", "check digit requires exactly 12 digits")
    total = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(digits12))
    return (10 - (total % 10)) % 10


def ean13_check_digit(code: str) -> int:
    """Return the EAN-13 check digit for a 12-digit (or 13-digit) input."""
    digits = _digits_only(code)
    if len(digits) == 12:
        return _check_digit(digits)
    if len(digits) == 13:
        return _check_digit(digits[:12])
    raise BarcodeError("BC-0002", "EAN-13 requires 12 or 13 digits")


def upca_check_digit(code: str) -> int:
    """Return the UPC-A check digit for an 11-digit (or 12-digit) input."""
    digits = _digits_only(code)
    if len(digits) == 11:
        return _check_digit("0" + digits)
    if len(digits) == 12:
        return _check_digit("0" + digits[:11])
    raise BarcodeError("BC-0003", "UPC-A requires 11 or 12 digits")


def validate_ean13(code: str) -> bool:
    """True when ``code`` is a structurally valid 13-digit EAN-13."""
    digits = _digits_only(code)
    if len(digits) != 13:
        return False
    return _check_digit(digits[:12]) == int(digits[12])


def validate_upca(code: str) -> bool:
    """True when ``code`` is a structurally valid 12-digit UPC-A."""
    digits = _digits_only(code)
    if len(digits) != 12:
        return False
    return _check_digit("0" + digits[:11]) == int(digits[11])


def upca_to_ean13(code: str) -> str:
    """Convert a 12-digit UPC-A to its 13-digit EAN-13 (leading zero)."""
    digits = _digits_only(code)
    if len(digits) != 12:
        raise BarcodeError("BC-0004", "UPC-A must be 12 digits")
    return "0" + digits


def ean13_to_upca(code: str) -> str:
    """Convert a 13-digit EAN-13 to UPC-A when it starts with zero."""
    digits = _digits_only(code)
    if len(digits) != 13:
        raise BarcodeError("BC-0005", "EAN-13 must be 13 digits")
    if not digits.startswith("0"):
        raise BarcodeError("BC-0006", "EAN-13 does not start with 0")
    return digits[1:]


def generate_ean13(first12_digits: str) -> str:
    """Return a complete 13-digit EAN-13 from its first 12 digits."""
    digits = _digits_only(first12_digits)
    if len(digits) != 12:
        raise BarcodeError("BC-0007", "provide exactly 12 digits")
    return digits + str(_check_digit(digits))


class ProductBarcode:
    """Immutable, parsed barcode value object."""

    def __init__(self, code: str) -> None:
        if not isinstance(code, str):
            raise BarcodeError("BC-0008", "barcode must be a string")
        self.raw = code
        self.digits = _digits_only(code)
        self.type = self._detect_type()
        self.check_digit = self._check_digit_value()
        self.is_valid = self._validate()
        self.normalized = self.digits if self.is_valid else ""

    def _detect_type(self) -> Optional[BarcodeType]:
        if len(self.digits) == 13:
            return BarcodeType.EAN13
        if len(self.digits) == 12:
            return BarcodeType.UPCA
        return None

    def _check_digit_value(self) -> Optional[int]:
        if self.type is BarcodeType.EAN13:
            return int(self.digits[12])
        if self.type is BarcodeType.UPCA:
            return int(self.digits[11])
        return None

    def _validate(self) -> bool:
        if self.type is BarcodeType.EAN13:
            return validate_ean13(self.digits)
        if self.type is BarcodeType.UPCA:
            return validate_upca(self.digits)
        return False

    def as_ean13(self) -> str:
        if self.type is BarcodeType.UPCA:
            return upca_to_ean13(self.digits)
        if self.type is BarcodeType.EAN13:
            return self.digits
        raise BarcodeError("BC-0009", "cannot normalise non-EAN/UPC barcode")

    def __str__(self) -> str:
        return self.digits

    def __repr__(self) -> str:
        return f"ProductBarcode({self.raw!r})"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, ProductBarcode):
            return self.digits == other.digits
        if isinstance(other, str):
            return self.digits == _digits_only(other)
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.digits)
