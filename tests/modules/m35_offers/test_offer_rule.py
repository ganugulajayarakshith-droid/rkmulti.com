"""Tests for M35 Offers — offer_rule."""

from __future__ import annotations

import unittest

from modules.m35_offers.offer_rule import OfferRule


class OfferRuleTests(unittest.TestCase):
    def test_evaluate_all_conditions(self) -> None:
        rule = OfferRule(
            "big veg order",
            offer_name="veg-offer",
            min_spend="500",
            min_quantity="3",
            business_lines=["veg"],
            customer_segments=["household"],
        )
        self.assertTrue(rule.evaluate(spend="600", quantity="4", business_line="veg", customer_segment="household"))
        self.assertFalse(rule.evaluate(spend="400", quantity="4", business_line="veg", customer_segment="household"))
        self.assertFalse(rule.evaluate(spend="600", quantity="4", business_line="fruits", customer_segment="household"))
        self.assertFalse(rule.evaluate(spend="600", quantity="4", business_line="veg", customer_segment="hotel"))

    def test_invalid_decimal_raises(self) -> None:
        with self.assertRaises(ValueError):
            OfferRule("x", min_spend="abc")


if __name__ == "__main__":
    unittest.main()
