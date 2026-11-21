"""M03 Identity & Access — customer_account.

Purpose
-------
Customer account linking a customer (M04) to an identity and login
identifier (phone / email) for app access.

Boundary
--------
* Reference data only. Customer details live in M04.

Code → tests/modules/m03_identity/test_customer_account.py · 🔒 locked (M03).
"""

from __future__ import annotations

from typing import Any, Dict, Optional

_VALID_STATUS = {"active", "inactive", "suspended"}


class CustomerAccount:
    def __init__(
        self,
        account_id: str,
        customer_id: str,
        *,
        user_id: Optional[str] = None,
        login_identifier: Optional[str] = None,
        status: str = "active",
    ) -> None:
        if not account_id.strip():
            raise ValueError("CA-0001: account_id cannot be empty")
        if not customer_id.strip():
            raise ValueError("CA-0002: customer_id cannot be empty")
        if status not in _VALID_STATUS:
            raise ValueError(f"CA-0003: invalid status {status!r}")
        self.account_id = account_id.strip()
        self.customer_id = customer_id.strip()
        self.user_id = user_id
        self.login_identifier = login_identifier
        self.status = status

    @property
    def is_active(self) -> bool:
        return self.status == "active"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "account_id": self.account_id,
            "customer_id": self.customer_id,
            "user_id": self.user_id,
            "login_identifier": self.login_identifier,
            "status": self.status,
        }
