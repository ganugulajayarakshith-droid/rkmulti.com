"""Tests for M35 Offers — offer_engine."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m35_offers.offer import Offer
from modules.m35_offers.offer_engine import OfferEngine
from modules.m35_offers.offer_rule import OfferRule


class OfferEngineTests(unittest.TestCase):
    def test_apply_line_without_rule(self) -> None:
        engine = OfferEngine([Offer("10% off", "percentage", "10")])
        applied, final = engine.apply_line("rice", "kirana", "2", "100")
        self.assertEqual(len(applied), 1)
        self.assertEqual(final, Decimal("180.00"))

    def test_rule_gates_offer(self) -> None:
        engine = OfferEngine(
            [Offer("bulk", "percentage", "10")],
            [OfferRule("bulk-rule", offer_name="bulk", min_quantity="5")],
        )
        applied, final = engine.apply_line("rice", "kirana", "2", "100")
        self.assertEqual(applied, [])
        self.assertEqual(final, Decimal("200.00"))

        applied, final = engine.apply_line("rice", "kirana", "5", "100")
        self.assertEqual(final, Decimal("450.00"))

    def test_multiple_offers_stack(self) -> None:
        engine = OfferEngine([
            Offer("a", "flat", "10"),
            Offer("b", "percentage", "10"),
        ])
        applied, final = engine.apply_line("rice", "kirana", "1", "100")
        self.assertEqual(len(applied), 2)
        self.assertEqual(final, Decimal("80.00"))


if __name__ == "__main__":
    unittest.main()
