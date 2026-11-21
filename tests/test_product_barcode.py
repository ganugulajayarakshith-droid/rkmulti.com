"""Tests for M05 Product Catalog — product_barcode."""

from __future__ import annotations

import unittest

from modules.m05_catalog.product_barcode import (
    BarcodeError,
    BarcodeType,
    ProductBarcode,
    ean13_check_digit,
    ean13_to_upca,
    generate_ean13,
    upca_check_digit,
    upca_to_ean13,
    validate_ean13,
    validate_upca,
)


class ProductBarcodeFunctionTests(unittest.TestCase):
    def test_known_valid_ean13(self) -> None:
        self.assertTrue(validate_ean13("4006381333931"))

    def test_known_invalid_ean13(self) -> None:
        self.assertFalse(validate_ean13("4006381333932"))
        self.assertFalse(validate_ean13("400638133393"))  # wrong length

    def test_known_valid_upca(self) -> None:
        self.assertTrue(validate_upca("036000291452"))

    def test_upca_to_ean13_conversion(self) -> None:
        self.assertEqual(upca_to_ean13("036000291452"), "0036000291452")
        self.assertTrue(validate_ean13("0036000291452"))

    def test_ean13_to_upca_conversion(self) -> None:
        self.assertEqual(ean13_to_upca("0036000291452"), "036000291452")
        with self.assertRaises(BarcodeError):
            ean13_to_upca("4006381333931")  # does not start with 0

    def test_generate_ean13(self) -> None:
        self.assertEqual(generate_ean13("400638133393"), "4006381333931")

    def test_check_digits(self) -> None:
        self.assertEqual(ean13_check_digit("400638133393"), 1)
        self.assertEqual(upca_check_digit("03600029145"), 2)

    def test_non_digit_characters_are_stripped(self) -> None:
        self.assertTrue(validate_ean13("4 006381 333931"))
        self.assertEqual(generate_ean13("4006-3813-3393"), "4006381333931")

    def test_invalid_length_raises(self) -> None:
        with self.assertRaises(BarcodeError):
            generate_ean13("123")
        with self.assertRaises(BarcodeError):
            upca_check_digit("1234567890123")


class ProductBarcodeValueObjectTests(unittest.TestCase):
    def test_parses_valid_ean13(self) -> None:
        barcode = ProductBarcode("4006381333931")
        self.assertTrue(barcode.is_valid)
        self.assertEqual(barcode.type, BarcodeType.EAN13)
        self.assertEqual(barcode.check_digit, 1)
        self.assertEqual(barcode.normalized, "4006381333931")

    def test_parses_valid_upca(self) -> None:
        barcode = ProductBarcode("036000291452")
        self.assertTrue(barcode.is_valid)
        self.assertEqual(barcode.type, BarcodeType.UPCA)
        self.assertEqual(barcode.as_ean13(), "0036000291452")

    def test_invalid_barcode_flagged(self) -> None:
        barcode = ProductBarcode("4006381333932")
        self.assertFalse(barcode.is_valid)
        self.assertEqual(barcode.normalized, "")

    def test_equality_and_hash(self) -> None:
        self.assertEqual(
            ProductBarcode("4006381333931"), ProductBarcode("4006381333931")
        )
        self.assertEqual(ProductBarcode("4006381333931"), "4006381333931")
        self.assertEqual(len({ProductBarcode("4006381333931")}), 1)

    def test_non_string_raises(self) -> None:
        with self.assertRaises(BarcodeError):
            ProductBarcode(1234)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
