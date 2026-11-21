"""M07 Pricing Engine — price_calculator.

Purpose
-------
Resolves the effective unit price for a product using priority:
contract price -> customer price -> price list -> daily rate, then
computes the line amount.

Boundary
--------
* Pricing resolution + line calculation. Money uses Decimal.

Code → tests/modules/m07_pricing/test_price_calculator.py · 🔒 locked (M07).
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Dict, Optional, Tuple

from modules.m07_pricing.contract_price import ContractPrice
from modules.m07_pricing.customer_price import CustomerPrice
from modules.m07_pricing.daily_rate import DailyRateBoard
from modules.m07_pricing.price_list import PriceList
from modules.m07_pricing.product_price_calc import calculate_amount


@dataclass
class PriceQuote:
    product_id: str
    quantity: Decimal
    unit_price: Decimal
    amount: Decimal
    source: str


class PriceCalculator:
    def __init__(
        self,
        price_list: Optional[PriceList] = None,
        daily_rates: Optional[DailyRateBoard] = None,
    ) -> None:
        self.price_list = price_list or PriceList("default", "default")
        self.daily_rates = daily_rates or DailyRateBoard()
        self.customer_prices: Dict[Tuple[str, str], CustomerPrice] = {}
        self.contract_prices: Dict[Tuple[str, str], ContractPrice] = {}

    def set_customer_price(self, price: CustomerPrice) -> None:
        self.customer_prices[(price.customer_id, price.product_id)] = price

    def set_contract_price(self, price: ContractPrice) -> None:
        self.contract_prices[(price.customer_id, price.product_id)] = price

    def resolve_price(
        self,
        product_id: str,
        *,
        customer_id: Optional[str] = None,
        quantity: object = Decimal("1"),
        on=None,
    ) -> Optional[Tuple[Decimal, str]]:
        qty = Decimal(str(quantity))
        if customer_id:
            contract = self.contract_prices.get((customer_id, product_id))
            if contract and contract.applies(qty, on):
                return (contract.price, "contract")
            customer = self.customer_prices.get((customer_id, product_id))
            if customer and customer.applies_on(on):
                return (customer.price, "customer")
        price = self.price_list.get_price(product_id, on)
        if price is not None:
            return (price, "price_list")
        daily = self.daily_rates.latest_rate(product_id, on)
        if daily is not None:
            return (daily, "daily")
        return None

    def calculate(
        self,
        product_id: str,
        quantity: object,
        *,
        customer_id: Optional[str] = None,
        on=None,
    ) -> Optional[PriceQuote]:
        qty = Decimal(str(quantity))
        if qty < 0:
            raise ValueError("PCALC-0001: quantity must be >= 0")
        resolved = self.resolve_price(product_id, customer_id=customer_id, quantity=qty, on=on)
        if resolved is None:
            return None
        unit_price, source = resolved
        return PriceQuote(
            product_id=product_id,
            quantity=qty,
            unit_price=unit_price,
            amount=calculate_amount(qty, unit_price),
            source=source,
        )
