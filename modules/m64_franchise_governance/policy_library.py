"""M64 Franchise Governance — policy_library.

Purpose
-------
Registry of governance policies with an M52 audit trail of publishes and
retirements.

Boundary
--------
* Storage + lookup + change audit. Policy data lives in policy.py.

Code → tests/modules/m64_franchise_governance/test_policy_library.py · 🔒 locked (M64).
"""

from __future__ import annotations

from typing import Dict, List, Optional

from modules.m52_support.audit_log import AuditLog
from modules.m64_franchise_governance.policy import Policy


class PolicyLibrary:
    def __init__(self, audit: Optional[AuditLog] = None) -> None:
        self._audit = audit if audit is not None else AuditLog()
        self._policies: Dict[str, Policy] = {}

    def publish(self, policy: Policy) -> Policy:
        if policy.policy_id in self._policies:
            raise ValueError(f"POLIB-0001: policy already exists {policy.policy_id!r}")
        self._policies[policy.policy_id] = policy
        self._audit.record("system", "publish_policy", policy.policy_id, details={"title": policy.title})
        return policy

    def get(self, policy_id: str) -> Optional[Policy]:
        return self._policies.get(policy_id)

    def all(self) -> List[Policy]:
        return list(self._policies.values())

    def by_category(self, category: str) -> List[Policy]:
        return [policy for policy in self._policies.values() if policy.category == category]

    def by_status(self, status: str) -> List[Policy]:
        return [policy for policy in self._policies.values() if policy.status == status]

    def retire(self, policy_id: str) -> Policy:
        policy = self._policies.get(policy_id)
        if policy is None:
            raise KeyError(f"POLIB-0002: unknown policy {policy_id!r}")
        policy.status = "retired"
        self._audit.record("system", "retire_policy", policy_id)
        return policy

    def mandatory_policies(self) -> List[Policy]:
        return [policy for policy in self._policies.values() if policy.mandatory]

    def count(self) -> int:
        return len(self._policies)

    def __len__(self) -> int:
        return len(self._policies)
