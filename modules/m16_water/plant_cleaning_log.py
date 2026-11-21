"""M16 Water Operations — plant_cleaning_log.

Purpose
-------
Cleaning log for plant areas/equipment.

Boundary
--------
* Cleaning log. No business logic.

Code → tests/modules/m16_water/test_plant_cleaning_log.py · 🔒 locked (M16).
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field
from typing import List, Optional, Union

DateLike = Union[dt.date, str]


def _coerce_date(value: Optional[DateLike]) -> Optional[dt.date]:
    if value is None:
        return None
    return value if isinstance(value, dt.date) else dt.date.fromisoformat(value)


@dataclass
class CleaningEntry:
    plant_id: str
    area: str
    date: Optional[dt.date] = None
    notes: str = ""


class PlantCleaningLog:
    def __init__(self) -> None:
        self.entries: List[CleaningEntry] = []

    def log(self, plant_id: str, area: str, *, date: Optional[DateLike] = None, notes: str = "") -> CleaningEntry:
        if not plant_id.strip():
            raise ValueError("PCL-0001: plant_id cannot be empty")
        entry = CleaningEntry(plant_id.strip(), area, _coerce_date(date), notes)
        self.entries.append(entry)
        return entry

    def entries_for(self, plant_id: str) -> List[CleaningEntry]:
        return [e for e in self.entries if e.plant_id == plant_id]

    def __len__(self) -> int:
        return len(self.entries)
