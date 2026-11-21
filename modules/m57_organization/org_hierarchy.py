"""M57 Organization & Branch Engine — org_hierarchy.

Purpose
-------
Tree operations over OrgUnit nodes: parent/child wiring, ancestry, depth, and
root lookup.

Boundary
--------
* Structure only. No business logic beyond the tree.

Code → tests/modules/m57_organization/test_org_hierarchy.py · 🔒 locked (M57).
"""

from __future__ import annotations

from typing import Dict, List, Optional

from modules.m57_organization.org_unit import OrgUnit


class OrgHierarchy:
    def __init__(self) -> None:
        self._units: Dict[str, OrgUnit] = {}
        self._children: Dict[str, List[str]] = {}

    def add(self, unit: OrgUnit) -> OrgUnit:
        if unit.org_unit_id in self._units:
            raise ValueError(f"OH-0001: unit already exists {unit.org_unit_id!r}")
        if unit.parent_id and unit.parent_id not in self._units:
            raise ValueError(f"OH-0002: unknown parent {unit.parent_id!r}")
        if unit.parent_id == unit.org_unit_id:
            raise ValueError("OH-0003: unit cannot be its own parent")
        self._units[unit.org_unit_id] = unit
        if unit.parent_id:
            self._children.setdefault(unit.parent_id, []).append(unit.org_unit_id)
        return unit

    def get(self, org_unit_id: str) -> Optional[OrgUnit]:
        return self._units.get(org_unit_id)

    def remove(self, org_unit_id: str) -> bool:
        if org_unit_id not in self._units:
            return False
        if self._children.get(org_unit_id):
            raise ValueError("OH-0004: cannot remove a unit with children")
        parent_id = self._units[org_unit_id].parent_id
        del self._units[org_unit_id]
        if parent_id and org_unit_id in self._children.get(parent_id, []):
            self._children[parent_id].remove(org_unit_id)
        return True

    def parent(self, org_unit_id: str) -> Optional[OrgUnit]:
        unit = self._units.get(org_unit_id)
        if not unit or not unit.parent_id:
            return None
        return self._units.get(unit.parent_id)

    def children(self, org_unit_id: str) -> List[OrgUnit]:
        return [self._units[cid] for cid in self._children.get(org_unit_id, []) if cid in self._units]

    def descendants(self, org_unit_id: str) -> List[OrgUnit]:
        result: List[OrgUnit] = []
        for child in self.children(org_unit_id):
            result.append(child)
            result.extend(self.descendants(child.org_unit_id))
        return result

    def ancestors(self, org_unit_id: str) -> List[OrgUnit]:
        result: List[OrgUnit] = []
        current = self.parent(org_unit_id)
        while current:
            result.append(current)
            current = self.parent(current.org_unit_id)
        return result

    def root(self) -> Optional[OrgUnit]:
        for unit in self._units.values():
            if unit.parent_id is None:
                return unit
        return None

    def depth(self, org_unit_id: str) -> int:
        if org_unit_id not in self._units:
            raise KeyError(f"OH-0005: unknown unit {org_unit_id!r}")
        return len(self.ancestors(org_unit_id))

    def is_ancestor(self, ancestor_id: str, org_unit_id: str) -> bool:
        return any(unit.org_unit_id == ancestor_id for unit in self.ancestors(org_unit_id))

    def by_type(self, unit_type: str) -> List[OrgUnit]:
        return [unit for unit in self._units.values() if unit.unit_type == unit_type]

    def __len__(self) -> int:
        return len(self._units)
