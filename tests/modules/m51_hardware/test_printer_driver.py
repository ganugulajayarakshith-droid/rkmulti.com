"""Tests for M51 Hardware — printer_driver."""

from __future__ import annotations

import unittest

from modules.m51_hardware.printer_driver import PrinterDriver


class PrinterDriverTests(unittest.TestCase):
    def test_print(self) -> None:
        printer = PrinterDriver("p1")
        job = printer.print_receipt("Receipt content")
        self.assertEqual(job["status"], "printed")
        self.assertEqual(len(printer), 1)

    def test_empty_content_raises(self) -> None:
        with self.assertRaises(ValueError):
            PrinterDriver("p1").print_receipt(" ")


if __name__ == "__main__":
    unittest.main()
