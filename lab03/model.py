"""Незмінна модель банківського рахунку."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType


@dataclass(frozen=True, slots=True)
class Transaction:
    """Транзакція: додатна сума - поповнення, від'ємна - зняття."""

    id: int
    amount: float
    description: str


@dataclass(frozen=True, slots=True)
class Account:
    """Незмінний банківський рахунок."""

    id: int
    owner: str
    balance: float
    transactions: tuple[Transaction, ...]
    flags: frozenset[str]
    # MappingProxyType нехешований, тому поле виключено з обчислення hash
    client_meta: Mapping[str, str] = field(hash=False)


def make_meta(**kwargs: str) -> Mapping[str, str]:
    """Повертає read-only view над копією словника."""
    return MappingProxyType(dict(kwargs))
