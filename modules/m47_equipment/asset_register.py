"""M47 Equipment — asset_register.

Purpose
-------
Central register of equipment assets with lookup and total value.

Boundary
--------
* Register + aggregation only. Asset math lives in its own files.

Code → tests/modules/m47_equipment/test_asset_register.py · 🔒 locked (M47).
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any, Dict, List, Optional

from modules.m47_equipment.equipment import Equipment


class AssetRegister:
    """Holds and looks up equipment assets."""

    def __init__(self) -> None:
        self._assets: Dict[str, Equipment] = {}

    def add(self, asset: Equipment) -> Equipment:
        if not isinstance(asset, Equipment):
            raise TypeError("ASR-0001: expected Equipment")
        self._assets[asset.equipment_id] = asset
        return asset

    def get(self, equipment_id: str) -> Equipment:
        if equipment_id not in self._assets:
            raise KeyError(f"ASR-0002: unknown equipment {equipment_id!r}")
        return self._assets[equipment_id]

    def remove(self, equipment_id: str) -> None:
        if equipment_id not in self._assets:
            raise KeyError(f"ASR-0002: unknown equipment {equipment_id!r}")
        del self._assets[equipment_id]

    def total_value(self) -> Decimal:
        return sum((asset.cost for asset in self._assets.values()), Decimal("0"))

    def assets(self) -> List[Equipment]:
        return list(self._assets.values())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_value": str(self.total_value()),
            "assets": [asset.to_dict() for asset in self._assets.values()],
        }

    def __len__(self) -> int:
        return len(self._assets)
