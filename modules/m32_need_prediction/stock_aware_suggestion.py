"""M32 Need Prediction — stock_aware_suggestion.

Purpose
-------
Filters predicted needs against current stock so the AI never suggests
buying something the customer already has enough of.

Boundary
--------
* Stock-aware filtering only. No demand math.

Code → tests/modules/m32_need_prediction/test_stock_aware_suggestion.py · 🔒 locked (M32).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List, Optional

from modules.m32_need_prediction.need_predictor import NeedPrediction

_ZERO = Decimal("0")


class StockAwareSuggestion:
    """A need annotated with the stock shortfall and a suggest/skip action."""

    def __init__(self, need: NeedPrediction, *, shortfall: Decimal, action: str = "suggest") -> None:
        self.need = need
        self.shortfall = shortfall
        self.action = action

    def to_dict(self) -> Dict[str, Any]:
        return {**self.need.to_dict(), "shortfall": str(self.shortfall), "action": self.action}


class StockAwareSuggester:
    """Suggests needs only when current stock does not already cover them."""

    def __init__(self, stock: Optional[Dict[str, object]] = None) -> None:
        self._stock: Dict[str, Decimal] = {k: self._to_decimal(v) for k, v in (stock or {}).items()}

    @staticmethod
    def _to_decimal(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"SS-0001: invalid stock quantity {value!r}") from exc

    def set_stock(self, product: str, quantity: object) -> None:
        self._stock[product] = self._to_decimal(quantity)

    def stock_of(self, product: str) -> Decimal:
        return self._stock.get(product, _ZERO)

    def suggest(self, needs: List[NeedPrediction]) -> List[StockAwareSuggestion]:
        result: List[StockAwareSuggestion] = []
        for need in needs:
            on_hand = self.stock_of(need.reorder.product)
            shortfall = need.reorder.suggested_quantity - on_hand
            if shortfall <= 0:
                result.append(StockAwareSuggestion(need, shortfall=_ZERO, action="skip"))
            else:
                result.append(StockAwareSuggestion(need, shortfall=shortfall, action="suggest"))
        return result

    def suggestions(self, needs: List[NeedPrediction]) -> List[StockAwareSuggestion]:
        return [s for s in self.suggest(needs) if s.action == "suggest"]

    def skipped(self, needs: List[NeedPrediction]) -> List[StockAwareSuggestion]:
        return [s for s in self.suggest(needs) if s.action == "skip"]

    def to_dict(self) -> Dict[str, Any]:
        return {k: str(v) for k, v in self._stock.items()}
