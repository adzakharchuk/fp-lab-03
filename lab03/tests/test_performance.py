"""Порівняння часу: мутабельна (до) та незмінна (після) версії."""

from lab03.core import add_transaction
from lab03.model import Account, Transaction, make_meta

N = 3000


def test_mutable_baseline() -> None:
    account = {"id": 1, "balance": 0.0, "transactions": [], "flags": set()}
    for i in range(N):
        account["transactions"].append({"id": i, "amount": 1.0})  # type: ignore[attr-defined]
        account["balance"] += 1.0  # type: ignore[operator]
    assert account["balance"] == N


def test_immutable_version() -> None:
    account = Account(1, "A", 0.0, (), frozenset(), make_meta())
    for i in range(N):
        account = add_transaction(account, Transaction(i, 1.0, "d"))
    assert account.balance == N
