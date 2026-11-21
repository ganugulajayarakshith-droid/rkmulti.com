"""M42 Agents — agent_ledger.

Purpose
-------
Tracks commission owed and paid per agent.

Boundary
--------
* Agent commission balance only.

Code → tests/modules/m42_agents/test_agent_ledger.py · 🔒 locked (M42).
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Any, Dict, List

_ZERO = Decimal("0")


class AgentLedger:
    """Commission balances per agent."""

    def __init__(self) -> None:
        self._balances: Dict[str, Decimal] = {}

    @staticmethod
    def _dec(value: object) -> Decimal:
        try:
            return Decimal(str(value))
        except InvalidOperation as exc:
            raise ValueError(f"AGL-0001: invalid decimal {value!r}") from exc

    @staticmethod
    def _require_id(agent_id: str) -> str:
        if not agent_id.strip():
            raise ValueError("AGL-0002: agent_id cannot be empty")
        return agent_id.strip()

    def record_commission(self, agent_id: str, amount: object) -> None:
        aid = self._require_id(agent_id)
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("AGL-0003: amount must be positive")
        self._balances[aid] = self._balances.get(aid, _ZERO) + amount_dec

    def record_payment(self, agent_id: str, amount: object) -> None:
        aid = self._require_id(agent_id)
        amount_dec = self._dec(amount)
        if amount_dec <= 0:
            raise ValueError("AGL-0003: amount must be positive")
        self._balances[aid] = self._balances.get(aid, _ZERO) - amount_dec

    def balance(self, agent_id: str) -> Decimal:
        return self._balances.get(self._require_id(agent_id), _ZERO)

    def agents(self) -> List[str]:
        return list(self._balances.keys())

    def to_dict(self) -> Dict[str, Any]:
        return {aid: str(balance) for aid, balance in self._balances.items()}

    def __len__(self) -> int:
        return len(self._balances)
