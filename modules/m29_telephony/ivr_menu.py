"""M29 Telephony Integration — ivr_menu.

Purpose
-------
An IVR menu mapping keypad digits to routing targets.

Boundary
--------
* Menu/routing data only.

Code → tests/modules/m29_telephony/test_ivr_menu.py · 🔒 locked (M29).
"""

from __future__ import annotations

from typing import Dict, Optional


class IvrMenu:
    def __init__(self, menu_id: str, name: str, *, greeting: str = "") -> None:
        if not menu_id.strip():
            raise ValueError("IVR-0001: menu_id cannot be empty")
        if not name.strip():
            raise ValueError("IVR-0002: name cannot be empty")
        self.menu_id = menu_id.strip()
        self.name = name.strip()
        self.greeting = greeting
        self._options: Dict[str, str] = {}

    def add_option(self, digit: str, target: str) -> None:
        if not digit.strip() or not target.strip():
            raise ValueError("IVR-0003: digit and target cannot be empty")
        self._options[digit.strip()] = target.strip()

    def route(self, digit: str) -> Optional[str]:
        return self._options.get(digit.strip())

    def options(self) -> Dict[str, str]:
        return dict(self._options)

    def __len__(self) -> int:
        return len(self._options)
