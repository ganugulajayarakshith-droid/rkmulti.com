"""Tests for M24 Vehicle — driver."""

from __future__ import annotations

import unittest

from modules.m24_vehicle.driver import Driver


class DriverTests(unittest.TestCase):
    def test_create(self) -> None:
        driver = Driver("d1", "Ravi", license_number="DL12345")
        self.assertEqual(driver.license_number, "DL12345")

    def test_empty_name_raises(self) -> None:
        with self.assertRaises(ValueError):
            Driver("d1", "  ")


if __name__ == "__main__":
    unittest.main()
