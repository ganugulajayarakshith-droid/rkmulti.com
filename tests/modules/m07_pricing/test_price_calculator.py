"""Tests for M07 Pricing Engine — price_calculator."""

from __future__ import annotations

import unittest
from decimal import Decimal

from modules.m07_pricing.contract_price import ContractPrice
from modules.m07_pricing.customer_price import CustomerPrice
from modules.m07_pricing.daily_rate import DailyRateBoard
from modules.m07_pricing.price_calculator import PriceCalculator
from modules.m07_pricing.price_list import PriceList


class PriceCalculatorTests(unittest.TestCase):
    def setUp(self) -> None:
        price_list = PriceList("pl1", "Retail")
        price_list.set_price("p1", "40")
        daily = DailyRateBoard()
        daily.set_rate("p2", "2026-10-01", "45")
        self.calc = PriceCalculator(price_list, daily)

    def test_resolves_from_price_list(self) -> None:
        price, source = self.calc.resolve_price("p1")
        self.assertEqual(price, Decimal("40"))
        self.assertEqual(source, "price_list")

    def test_resolves_from_daily_rate(self) -> None:
        price, source = self.calc.resolve_price("p2", on="2026-10-01")
        self.assertEqual(price, Decimal("45"))
        self.assertEqual(source, "daily")

    def test_customer_price_overrides_list(self) -> None:
        self.calc.set_customer_price(CustomerPrice("c1", "p1", "38"))
        price, source = self.calc.resolve_price("p1", customer_id="c1")
        self.assertEqual(price, Decimal("38"))
        self.assertEqual(source, "customer")

    def test_contract_price_overrides_customer(self) -> None:
        self.calc.set_customer_price(CustomerPrice("c1", "p1", "38"))
        self.calc.set_contract_price(ContractPrice("ct1", "c1", "p1", "35", min_quantity="10"))
        price, source = self.calc.resolve_price("p1", customer_id="c1", quantity="10")
        self.assertEqual(price, Decimal("35"))
        self.assertEqual(source, "contract")

    def test_contract_below_threshold_falls_back(self) -> None:
        self.calc.set_customer_price(CustomerPrice("c1", "p1", "38"))
        self.calc.set_contract_price(ContractPrice("ct1", "c1", "p1", "35", min_quantity="10"))
        price, source = self.calc.resolve_price("p1", customer_id="c1", quantity="5")
        self.assertEqual(source, "customer")

    def test_calculate_line_amount(self) -> None:
        quote = self.calc.calculate("p1", "2.5")
        self.assertEqual(quote.amount, Decimal("100.00"))

    def test_unknown_product_returns_none(self) -> None:
        self.assertIsNone(self.calc.calculate("nope", "1"))


if __name__ == "__main__":
    unittest.main()
