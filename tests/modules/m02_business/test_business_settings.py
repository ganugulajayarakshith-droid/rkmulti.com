"""Tests for M02 Business Management — business_settings."""

from __future__ import annotations

import unittest

from modules.m02_business.business_settings import BusinessSettings


class BusinessSettingsTests(unittest.TestCase):
    def test_defaults(self) -> None:
        settings = BusinessSettings()
        self.assertEqual(settings.currency, "INR")
        self.assertEqual(settings.timezone, "Asia/Kolkata")

    def test_get_set(self) -> None:
        settings = BusinessSettings()
        settings.set("low_stock_threshold", 10)
        self.assertEqual(settings.get("low_stock_threshold"), 10)

    def test_get_required_raises(self) -> None:
        settings = BusinessSettings()
        with self.assertRaises(KeyError):
            settings.get_required("missing")

    def test_update_and_delete(self) -> None:
        settings = BusinessSettings()
        settings.update({"a": 1})
        self.assertTrue(settings.delete("a"))
        self.assertFalse(settings.delete("a"))

    def test_default_business_line_validated(self) -> None:
        settings = BusinessSettings(default_business_line="veg")
        self.assertEqual(settings.default_business_line, "veg")
        with self.assertRaises(ValueError):
            BusinessSettings(default_business_line="nope")

    def test_invalid_currency_raises(self) -> None:
        with self.assertRaises(ValueError):
            BusinessSettings(currency="INR1")

    def test_to_dict(self) -> None:
        settings = BusinessSettings(invoice_prefix="INV")
        settings.set("x", 1)
        data = settings.to_dict()
        self.assertEqual(data["invoice_prefix"], "INV")
        self.assertEqual(data["x"], 1)


if __name__ == "__main__":
    unittest.main()
