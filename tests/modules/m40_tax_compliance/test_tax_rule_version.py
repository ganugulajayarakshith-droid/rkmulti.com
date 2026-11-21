"""Tests for M40 Tax — tax_rule_version."""

from __future__ import annotations

import datetime as dt
import unittest
from decimal import Decimal

from modules.m40_tax_compliance.tax_rule_version import TaxRuleCatalog, TaxRuleVersion


class TaxRuleCatalogTests(unittest.TestCase):
    def _catalog(self) -> TaxRuleCatalog:
        catalog = TaxRuleCatalog()
        catalog.add_version(TaxRuleVersion("gst", "v1", dt.date(2023, 1, 1), "18"))
        catalog.add_version(TaxRuleVersion("gst", "v2", dt.date(2024, 1, 1), "12"))
        return catalog

    def test_current(self) -> None:
        catalog = self._catalog()
        self.assertEqual(catalog.current("gst", dt.date(2024, 6, 1)).rate, Decimal("12"))
        self.assertEqual(catalog.current("gst", dt.date(2023, 6, 1)).rate, Decimal("18"))

    def test_get_by_version(self) -> None:
        catalog = self._catalog()
        self.assertEqual(catalog.get("gst", "v1").rate, Decimal("18"))

    def test_invalid_raises(self) -> None:
        with self.assertRaises(ValueError):
            TaxRuleVersion("", "v1", dt.date(2024, 1, 1), "18")
        with self.assertRaises(ValueError):
            TaxRuleVersion("gst", "v1", dt.date(2024, 1, 1), "-1")


if __name__ == "__main__":
    unittest.main()
