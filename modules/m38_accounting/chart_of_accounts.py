"""M38 Accounting — chart_of_accounts.

Purpose
-------
Account definitions (asset, liability, equity, income, expense) with normal
balances, plus a standard chart used by ledger and journal entries.

Boundary
--------
* Account reference only. No posting or balance math.

Code → tests/modules/m38_accounting/test_chart_of_accounts.py · 🔒 locked (M38).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

_ACCOUNT_TYPES = {"asset", "liability", "equity", "income", "expense"}

STANDARD_ACCOUNTS = [
    ("1000", "Cash", "asset"),
    ("1100", "Bank", "asset"),
    ("1200", "Accounts Receivable", "asset"),
    ("1300", "Inventory", "asset"),
    ("2000", "Accounts Payable", "liability"),
    ("2100", "GST Payable", "liability"),
    ("3000", "Owner Capital", "equity"),
    ("3100", "Drawings", "equity"),
    ("4000", "Sales", "income"),
    ("5000", "Cost of Goods Sold", "expense"),
    ("6000", "Rent", "expense"),
    ("6100", "Salaries", "expense"),
    ("6200", "Utilities", "expense"),
]


class Account:
    """A single account in the chart."""

    def __init__(self, code: str, name: str, account_type: str, *, normal_balance: Optional[str] = None) -> None:
        if not code.strip():
            raise ValueError("COA-0001: code cannot be empty")
        if not name.strip():
            raise ValueError("COA-0002: name cannot be empty")
        if account_type not in _ACCOUNT_TYPES:
            raise ValueError(f"COA-0003: invalid account_type {account_type!r}")
        if normal_balance is None:
            normal_balance = "debit" if account_type in {"asset", "expense"} else "credit"
        if normal_balance not in {"debit", "credit"}:
            raise ValueError(f"COA-0004: invalid normal_balance {normal_balance!r}")
        self.code = code.strip()
        self.name = name.strip()
        self.account_type = account_type
        self.normal_balance = normal_balance

    def to_dict(self) -> Dict[str, Any]:
        return {
            "code": self.code,
            "name": self.name,
            "account_type": self.account_type,
            "normal_balance": self.normal_balance,
        }


class ChartOfAccounts:
    """A registry of accounts keyed by code."""

    def __init__(self, accounts: Optional[List[Account]] = None) -> None:
        self._accounts: Dict[str, Account] = {}
        for code, name, account_type in STANDARD_ACCOUNTS:
            self.add(Account(code, name, account_type))
        for account in accounts or []:
            self.add(account)

    def add(self, account: Account) -> Account:
        if not isinstance(account, Account):
            raise TypeError("COA-0005: expected Account")
        self._accounts[account.code] = account
        return account

    def get(self, code: str) -> Optional[Account]:
        return self._accounts.get(code)

    def has(self, code: str) -> bool:
        return code in self._accounts

    def by_type(self, account_type: str) -> List[Account]:
        return [a for a in self._accounts.values() if a.account_type == account_type]

    def to_dict(self) -> Dict[str, Any]:
        return {code: account.to_dict() for code, account in self._accounts.items()}

    def __len__(self) -> int:
        return len(self._accounts)
