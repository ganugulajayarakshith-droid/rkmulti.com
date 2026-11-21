"""M29 Telephony Integration — call_routing.

Purpose
-------
Routes calls to a destination/target (department, extension, branch).

Boundary
--------
* Routing data only.

Code → tests/modules/m29_telephony/test_call_routing.py · 🔒 locked (M29).
"""

from __future__ import annotations

from typing import Dict, Optional


class CallRouting:
    def __init__(self) -> None:
        self._routes: Dict[str, str] = {}

    def set_route(self, destination: str, target: str) -> None:
        if not destination.strip() or not target.strip():
            raise ValueError("CRT-0001: destination and target cannot be empty")
        self._routes[destination.strip()] = target.strip()

    def route(self, destination: str) -> Optional[str]:
        return self._routes.get(destination.strip())

    def remove_route(self, destination: str) -> bool:
        return self._routes.pop(destination.strip(), None) is not None

    def routes(self) -> Dict[str, str]:
        return dict(self._routes)

    def __len__(self) -> int:
        return len(self._routes)
