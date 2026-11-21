"""Tests for M01 Core Kernel — validator."""

from __future__ import annotations

import unittest
from decimal import Decimal

from core.validator import (
    ValidationError,
    require,
    validate_choice,
    validate_decimal,
    validate_email,
    validate_int,
    validate_phone,
    validate_string,
)


class ValidatorTests(unittest.TestCase):
    def test_require(self) -> None:
        require(True, "ok")
        with self.assertRaises(ValidationError) as ctx:
            require(False, "boom", code="V-1", field="f")
        self.assertEqual(ctx.exception.code, "V-1")

    def test_validate_string(self) -> None:
        self.assertEqual(validate_string("  hi ", field="x"), "hi")
        with self.assertRaises(ValidationError):
            validate_string("", field="x")
        with self.assertRaises(ValidationError):
            validate_string("abc", field="x", min_length=5)

    def test_validate_int(self) -> None:
        self.assertEqual(validate_int(5, field="x"), 5)
        with self.assertRaises(ValidationError):
            validate_int("5", field="x")
        with self.assertRaises(ValidationError):
            validate_int(0, field="x", minimum=1)

    def test_validate_decimal(self) -> None:
        self.assertEqual(validate_decimal("12.50", field="x"), Decimal("12.50"))
        with self.assertRaises(ValidationError):
            validate_decimal("abc", field="x")
        with self.assertRaises(ValidationError):
            validate_decimal("1", field="x", minimum=Decimal("2"))

    def test_validate_choice(self) -> None:
        self.assertEqual(validate_choice("a", ["a", "b"], field="x"), "a")
        with self.assertRaises(ValidationError):
            validate_choice("c", ["a", "b"], field="x")

    def test_validate_email(self) -> None:
        self.assertEqual(validate_email("a@b.com", field="x"), "a@b.com")
        with self.assertRaises(ValidationError):
            validate_email("nope", field="x")

    def test_validate_phone(self) -> None:
        self.assertEqual(validate_phone("9876543210", field="x"), "9876543210")
        with self.assertRaises(ValidationError):
            validate_phone("abc", field="x")


if __name__ == "__main__":
    unittest.main()
