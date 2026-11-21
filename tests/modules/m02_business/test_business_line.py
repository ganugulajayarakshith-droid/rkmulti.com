"""Tests for M02 Business Management — business_line."""

from __future__ import annotations

import unittest

from modules.m02_business.business_line import BUSINESS_LINE_LABELS, BusinessLine


class BusinessLineTests(unittest.TestCase):
    def test_exactly_seven_business_lines(self) -> None:
        self.assertEqual(len(BusinessLine.all_values()), 7)
        expected = [
            "veg",
            "fruits",
            "kirana",
            "ro_water",
            "alkaline_water",
            "laundry",
            "dehydration",
        ]
        self.assertEqual(BusinessLine.all_values(), expected)

    def test_from_value_normalizes_whitespace_and_case(self) -> None:
        self.assertEqual(BusinessLine.from_value("  VEG "), BusinessLine.VEG)
        self.assertEqual(BusinessLine.from_value("Ro_Water"), BusinessLine.RO_WATER)
        self.assertEqual(BusinessLine.from_value(BusinessLine.LAUNDRY), BusinessLine.LAUNDRY)

    def test_from_value_invalid_returns_none(self) -> None:
        self.assertIsNone(BusinessLine.from_value("electronics"))
        self.assertIsNone(BusinessLine.from_value(None))
        self.assertIsNone(BusinessLine.from_value(42))

    def test_parse_raises_with_stable_code(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            BusinessLine.parse("nope")
        self.assertIn("BL-0001", str(ctx.exception))

    def test_is_valid(self) -> None:
        self.assertTrue(BusinessLine.is_valid("ro_water"))
        self.assertFalse(BusinessLine.is_valid(""))

    def test_labels(self) -> None:
        self.assertEqual(BusinessLine.RO_WATER.label, "RO Water")
        self.assertEqual(BusinessLine.ALKALINE_WATER.label, "Alkaline Water")

    def test_sells_descriptions(self) -> None:
        self.assertEqual(BusinessLine.VEG.sells, "loose vegetables")
        self.assertEqual(BusinessLine.LAUNDRY.sells, "wash / iron / dry-clean / express")

    def test_water_and_food_classification(self) -> None:
        self.assertTrue(BusinessLine.RO_WATER.is_water)
        self.assertTrue(BusinessLine.ALKALINE_WATER.is_water)
        self.assertFalse(BusinessLine.VEG.is_water)
        self.assertTrue(BusinessLine.VEG.is_food)
        self.assertTrue(BusinessLine.DEHYDRATION.is_food)
        self.assertFalse(BusinessLine.LAUNDRY.is_food)

    def test_label_map(self) -> None:
        self.assertEqual(BUSINESS_LINE_LABELS["laundry"], "Laundry")
        self.assertEqual(len(BUSINESS_LINE_LABELS), 7)


if __name__ == "__main__":
    unittest.main()
