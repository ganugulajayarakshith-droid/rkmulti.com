"""M58 Franchise Management — franchise_service.

Purpose
-------
Franchise registry orchestration: franchises, agreements, royalty calculators,
and fees, with an M52 audit trail of significant actions.

Boundary
--------
* Orchestration only. Data/calculation lives in sibling files.

Code → tests/modules/m58_franchise/test_franchise_service.py · 🔒 locked (M58).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from modules.m52_support.audit_log import AuditLog
from modules.m58_franchise.franchise import Franchise
from modules.m58_franchise.franchise_agreement import FranchiseAgreement
from modules.m58_franchise.franchise_fee import FeeRecord, FranchiseFee
from modules.m58_franchise.royalty import RoyaltyCalculator


class FranchiseService:
    def __init__(self, *, audit: Optional[AuditLog] = None) -> None:
        self._audit = audit if audit is not None else AuditLog()
        self._franchises: Dict[str, Franchise] = {}
        self._agreements: Dict[str, FranchiseAgreement] = {}
        self._royalties: Dict[str, RoyaltyCalculator] = {}
        self._fees = FranchiseFee()

    def register(self, franchise: Franchise) -> Franchise:
        if franchise.franchise_id in self._franchises:
            raise ValueError(f"FSV-0001: franchise already exists {franchise.franchise_id!r}")
        self._franchises[franchise.franchise_id] = franchise
        self._audit.record("system", "register", franchise.franchise_id, details={"name": franchise.name})
        return franchise

    def get(self, franchise_id: str) -> Optional[Franchise]:
        return self._franchises.get(franchise_id)

    def list(self) -> List[Franchise]:
        return list(self._franchises.values())

    def active_franchises(self) -> List[Franchise]:
        return [franchise for franchise in self._franchises.values() if franchise.is_active]

    def set_agreement(self, agreement: FranchiseAgreement) -> FranchiseAgreement:
        if agreement.franchise_id not in self._franchises:
            raise ValueError(f"FSV-0002: unknown franchise {agreement.franchise_id!r}")
        self._agreements[agreement.franchise_id] = agreement
        self._audit.record("system", "set_agreement", agreement.franchise_id, details={"agreement_id": agreement.agreement_id})
        return agreement

    def agreement_for(self, franchise_id: str) -> Optional[FranchiseAgreement]:
        return self._agreements.get(franchise_id)

    def set_royalty(self, franchise_id: str, calculator: RoyaltyCalculator) -> None:
        if franchise_id not in self._franchises:
            raise ValueError(f"FSV-0002: unknown franchise {franchise_id!r}")
        self._royalties[franchise_id] = calculator

    def royalty_due(self, franchise_id: str, revenue: object) -> Decimal:
        if franchise_id not in self._franchises:
            raise ValueError(f"FSV-0002: unknown franchise {franchise_id!r}")
        calculator = self._royalties.get(franchise_id)
        if calculator is None:
            raise ValueError(f"FSV-0003: no royalty calculator for franchise {franchise_id!r}")
        return calculator.royalty_for(revenue)

    def charge_fee(self, franchise_id: str, fee_type: str, amount: object, *, reference: Optional[str] = None) -> FeeRecord:
        if franchise_id not in self._franchises:
            raise ValueError(f"FSV-0002: unknown franchise {franchise_id!r}")
        record = self._fees.charge(franchise_id, fee_type, amount, reference=reference)
        self._audit.record("system", "charge_fee", franchise_id, details={"fee_type": fee_type, "amount": str(record.amount)})
        return record

    def fees_due(self, franchise_id: str) -> Decimal:
        return self._fees.total_for(franchise_id)

    def health(self, franchise_id: str) -> Dict[str, Any]:
        franchise = self._franchises.get(franchise_id)
        if franchise is None:
            raise ValueError(f"FSV-0002: unknown franchise {franchise_id!r}")
        agreement = self._agreements.get(franchise_id)
        return {
            "franchise_id": franchise_id,
            "status": franchise.status,
            "has_agreement": agreement is not None,
            "agreement_status": agreement.status if agreement else None,
            "fees_due": str(self._fees.total_for(franchise_id)),
        }

    def __len__(self) -> int:
        return len(self._franchises)
