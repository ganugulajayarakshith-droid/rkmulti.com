"""Tests for M40 Tax — ca_export."""

from __future__ import annotations

import unittest

from modules.m40_tax_compliance.ca_export import CaExport


class CaExportTests(unittest.TestCase):
    def test_export(self) -> None:
        export = CaExport()
        export.add_record({"type": "sale", "amount": "100"})
        export.add_record({"type": "expense", "amount": "40"})
        result = export.export("json")
        self.assertEqual(result["count"], 2)
        self.assertEqual(result["format"], "json")

    def test_invalid_raises(self) -> None:
        export = CaExport()
        with self.assertRaises(TypeError):
            export.add_record("not-a-dict")  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            export.export("xml")


if __name__ == "__main__":
    unittest.main()
