"""M57 Organization & Branch Engine — branch_network.

Purpose
-------
Registry of physical branches (M02 Branch) with lookups and business-line
coverage queries.

Boundary
--------
* Reference registry + queries. No pricing/stock/process logic.

Code → tests/modules/m57_organization/test_branch_network.py · 🔒 locked (M57).
"""

from __future__ import annotations

from typing import Dict, Iterator, List, Optional

from modules.m02_business.branch import Branch
from modules.m02_business.business_line import BusinessLine


class BranchNetwork:
    def __init__(self) -> None:
        self._branches: Dict[str, Branch] = {}

    def register(self, branch: Branch) -> Branch:
        if branch.branch_code in self._branches:
            raise ValueError(f"BN-0001: branch already exists {branch.branch_code!r}")
        self._branches[branch.branch_code] = branch
        return branch

    def unregister(self, branch_code: str) -> bool:
        return self._branches.pop(branch_code, None) is not None

    def get(self, branch_code: str) -> Optional[Branch]:
        return self._branches.get(branch_code)

    def active_branches(self) -> List[Branch]:
        return [branch for branch in self._branches.values() if branch.is_active]

    def inactive_branches(self) -> List[Branch]:
        return [branch for branch in self._branches.values() if not branch.is_active]

    def branches_for_line(self, business_line: str) -> List[Branch]:
        canonical = BusinessLine.parse(business_line).value
        return [branch for branch in self._branches.values() if canonical in branch.business_lines]

    def business_line_coverage(self) -> Dict[str, List[str]]:
        coverage: Dict[str, List[str]] = {}
        for branch in self._branches.values():
            for line in branch.business_lines:
                coverage.setdefault(line, []).append(branch.branch_code)
        return coverage

    @property
    def count(self) -> int:
        return len(self._branches)

    @property
    def active_count(self) -> int:
        return len(self.active_branches())

    def __len__(self) -> int:
        return len(self._branches)

    def __contains__(self, branch_code: str) -> bool:
        return branch_code in self._branches

    def __iter__(self) -> Iterator[Branch]:
        return iter(self._branches.values())
