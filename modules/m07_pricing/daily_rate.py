"""M07 Pricing Engine — daily_rate.

Purpose
-------
Daily rates for volatile produce (veg/fruit) keyed by product and date.

Boundary
--------
* Pricing data + lookup. Money uses Decimal.

Code → tests/modules/m07_pricing/test_daily_rate.py · 🔒 locked (M07).
"""

from __future__ import annotations

import datetime as dt
from decimal import Decimal
from typing import Dict, List, Optional, Tuple, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: DateLike) -> dt.date:
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


class DailyRateBoard:
    def __init__(self) -> None:
        self._rates: Dict[Tuple[str, dt.date], Decimal] = {}

    def set_rate(self, product_id: str, rate_date: DateLike, rate: object) -> None:
        value = Decimal(str(rate))
        if value < 0:
            raise ValueError("DR-0001: rate cannot be negative")
        self._rates[(product_id, _coerce_date(rate_date))] = value

    def get_rate(self, product_id: str, rate_date: DateLike) -> Optional[Decimal]:
        return self._rates.get((product_id, _coerce_date(rate_date)))

    def latest_rate(self, product_id: str, on: Optional[DateLike] = None) -> Optional[Decimal]:
        today = _coerce_date(on) if on is not None else dt.date.today()
        candidates = [
            (d, rate)
            for (pid, d), rate in self._rates.items()
            if pid == product_id and d <= today
        ]
        if not candidates:
            return None
        candidates.sort(key=lambda item: item[0])
        return candidates[-1][1]

    def rates_for(self, product_id: str) -> Dict[dt.date, Decimal]:
        return {
            d: rate
            for (pid, d), rate in self._rates.items()
            if pid == product_id
        }

    def __len__(self) -> int:
        return len(self._rates)
