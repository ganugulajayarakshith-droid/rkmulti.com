"""Tests for M51 Hardware — barcode_scanner."""

from __future__ import annotations

import unittest

from modules.m51_hardware.barcode_scanner import BarcodeScanner


class BarcodeScannerTests(unittest.TestCase):
    def test_scan(self) -> None:
        scanner = BarcodeScanner("b1")
        result = scanner.scan(" 89012345 ")
        self.assertEqual(result["code"], "89012345")
        self.assertTrue(result["valid"])

    def test_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            BarcodeScanner("b1").scan(" ")


if __name__ == "__main__":
    unittest.main()
