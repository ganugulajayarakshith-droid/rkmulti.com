"""M18 Quality & Food Safety — hygiene_checklist.

Purpose
-------
A hygiene checklist with checkable items.

Boundary
--------
* Checklist data.

Code → tests/modules/m18_quality/test_hygiene_checklist.py · 🔒 locked (M18).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class HygieneItem:
    item: str
    checked: bool = False


class HygieneChecklist:
    def __init__(self, checklist_id: str, *, items: List[str] = None) -> None:
        if not checklist_id.strip():
            raise ValueError("HC-0001: checklist_id cannot be empty")
        self.checklist_id = checklist_id.strip()
        self.items: List[HygieneItem] = []
        for item in items or []:
            self.add_item(item)

    def add_item(self, item: str) -> None:
        self.items.append(HygieneItem(item))

    def check_item(self, item: str) -> bool:
        for i in self.items:
            if i.item == item:
                i.checked = True
                return True
        return False

    def is_complete(self) -> bool:
        return bool(self.items) and all(i.checked for i in self.items)

    def checked_count(self) -> int:
        return sum(1 for i in self.items if i.checked)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "checklist_id": self.checklist_id,
            "items": [{"item": i.item, "checked": i.checked} for i in self.items],
        }
