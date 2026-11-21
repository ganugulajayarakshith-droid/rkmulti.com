"""M42 Agents — agent.

Purpose
-------
An agent (mandi commission agent or sales agent) with contact and active
status.

Boundary
--------
* Agent reference data only.

Code → tests/modules/m42_agents/test_agent.py · 🔒 locked (M42).
"""

from __future__ import annotations

import uuid
from typing import Any, Dict, Optional

_AGENT_TYPES = {"mandi", "sales"}


class Agent:
    """A mandi or sales agent."""

    def __init__(
        self,
        name: str,
        agent_type: str,
        *,
        contact: str = "",
        active: bool = True,
        agent_id: Optional[str] = None,
    ) -> None:
        if not name.strip():
            raise ValueError("AGT-0001: name cannot be empty")
        if agent_type not in _AGENT_TYPES:
            raise ValueError(f"AGT-0002: invalid agent_type {agent_type!r}")
        self.agent_id = agent_id or uuid.uuid4().hex
        self.name = name.strip()
        self.agent_type = agent_type
        self.contact = contact
        self.active = active

    def deactivate(self) -> None:
        self.active = False

    def activate(self) -> None:
        self.active = True

    def is_active(self) -> bool:
        return self.active

    def to_dict(self) -> Dict[str, Any]:
        return {
            "agent_id": self.agent_id,
            "name": self.name,
            "agent_type": self.agent_type,
            "contact": self.contact,
            "active": self.active,
        }
