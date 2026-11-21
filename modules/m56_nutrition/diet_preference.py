"""M56 Nutrition — diet_preference.

Purpose
-------
Diet preferences (type + allergies) and food-eligibility checks.

Boundary
--------
* Preference rules only. No nutrition advice.

Code → tests/modules/m56_nutrition/test_diet_preference.py · 🔒 locked (M56).
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional

_DIET_TYPES = {"veg", "non_veg", "vegan", "eggetarian"}


class DietPreference:
    """Diet type and allergy preferences."""

    def __init__(self, diet_type: str = "veg", allergies: Optional[Iterable[str]] = None) -> None:
        if diet_type not in _DIET_TYPES:
            raise ValueError(f"DPR-0001: invalid diet_type {diet_type!r}")
        self.diet_type = diet_type
        self.allergies = {a.strip().lower() for a in (allergies or ()) if a.strip()}

    def is_allowed(self, tags: Iterable[str]) -> bool:
        tag_set = {tag.strip().lower() for tag in tags}
        if tag_set & self.allergies:
            return False
        if self.diet_type == "vegan" and "non_veg" in tag_set:
            return False
        if self.diet_type == "veg" and "non_veg" in tag_set:
            return False
        if self.diet_type == "eggetarian" and "meat" in tag_set:
            return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {"diet_type": self.diet_type, "allergies": sorted(self.allergies)}

    def __len__(self) -> int:
        return len(self.allergies)
