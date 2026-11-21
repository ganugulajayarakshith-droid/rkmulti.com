"""M34 Loyalty — points_wallet.

Purpose
-------
A single loyalty wallet per customer, shared across all seven business lines.
Credits earn points, debits spend them; the wallet keeps full history.

Boundary
--------
* Balance + history only. Earning rules live in loyalty_calculator.

Code → tests/modules/m34_loyalty/test_points_wallet.py · 🔒 locked (M34).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from modules.m34_loyalty.points_transaction import PointsTransaction


class PointsWallet:
    """A customer's loyalty points balance and history."""

    def __init__(self, customer_id: str, initial_balance: int = 0) -> None:
        if not customer_id.strip():
            raise ValueError("PW-0001: customer_id cannot be empty")
        try:
            balance = int(initial_balance)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"PW-0002: invalid initial_balance {initial_balance!r}") from exc
        if balance < 0:
            raise ValueError("PW-0003: initial_balance cannot be negative")
        self.customer_id = customer_id.strip()
        self._balance = balance
        self._transactions: List[PointsTransaction] = []

    def credit(
        self,
        points: int,
        *,
        reason: str,
        business_line: str,
        order_id: Optional[str] = None,
    ) -> PointsTransaction:
        if points <= 0:
            raise ValueError("PW-0004: credit points must be positive")
        self._balance += points
        transaction = PointsTransaction(
            self.customer_id,
            points,
            reason=reason,
            business_line=business_line,
            order_id=order_id,
        )
        self._transactions.append(transaction)
        return transaction

    def debit(self, points: int, *, reason: str, business_line: str) -> PointsTransaction:
        if points <= 0:
            raise ValueError("PW-0005: debit points must be positive")
        if points > self._balance:
            raise ValueError("PW-0006: insufficient points")
        self._balance -= points
        transaction = PointsTransaction(
            self.customer_id,
            -points,
            reason=reason,
            business_line=business_line,
        )
        self._transactions.append(transaction)
        return transaction

    @property
    def balance(self) -> int:
        return self._balance

    def can_redeem(self, points: int) -> bool:
        return points > 0 and points <= self._balance

    def transactions(self) -> List[PointsTransaction]:
        return list(self._transactions)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "customer_id": self.customer_id,
            "balance": self._balance,
            "transactions": [t.to_dict() for t in self._transactions],
        }

    def __len__(self) -> int:
        return len(self._transactions)
