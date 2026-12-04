"""Тести незмінності, хешованості та pure-оновлень."""

from dataclasses import FrozenInstanceError

import pytest

from lab03.core import add_flag, add_transaction, block_account, unblock_account
from lab03.model import Account, Transaction, make_meta


@pytest.fixture
def account() -> Account:
    return Account(
        id=1,
        owner="Anna",
        balance=100.0,
        transactions=(Transaction(1, 100.0, "deposit"),),
        flags=frozenset({"verified"}),
        client_meta=make_meta(city="Lviv", tier="gold"),
    )


def test_add_transaction_no_mutation(account: Account) -> None:
    original = (
        account.balance,
        account.transactions,
        account.flags,
        dict(account.client_meta),
    )
    new = add_transaction(account, Transaction(2, -30.0, "atm"))
    assert original == (
        account.balance,
        account.transactions,
        account.flags,
        dict(account.client_meta),
    )
    assert new is not account
    assert new.balance == 70.0
    assert len(new.transactions) == 2
    assert len(account.transactions) == 1


def test_flags_and_block(account: Account) -> None:
    flagged = add_flag(account, "vip")
    blocked = block_account(account)
    assert "vip" in flagged.flags and "vip" not in account.flags
    assert "blocked" in blocked.flags and "blocked" not in account.flags
    assert unblock_account(blocked).flags == account.flags


def test_blocked_account_rejects_transaction(account: Account) -> None:
    with pytest.raises(ValueError):
        add_transaction(block_account(account), Transaction(3, 5.0, "x"))


def test_frozen_fields(account: Account) -> None:
    with pytest.raises(FrozenInstanceError):
        account.balance = 0.0  # type: ignore[misc]


def test_collections_are_immutable(account: Account) -> None:
    assert isinstance(account.transactions, tuple)
    assert isinstance(account.flags, frozenset)
    with pytest.raises(AttributeError):
        account.transactions.append(Transaction(9, 1.0, "x"))  # type: ignore[attr-defined]
    with pytest.raises(AttributeError):
        account.flags.add("x")  # type: ignore[attr-defined]


def test_meta_is_read_only(account: Account) -> None:
    with pytest.raises(TypeError):
        account.client_meta["city"] = "Kyiv"  # type: ignore[index]


def test_meta_copy_isolated_from_source() -> None:
    source = {"a": "1"}
    meta = make_meta(**source)
    source["a"] = "2"
    assert meta["a"] == "1"


def test_hashability(account: Account) -> None:
    other = add_transaction(account, Transaction(2, 10.0, "x"))
    assert len({account, other, account}) == 2
    assert {account: "key"}[account] == "key"
    assert hash(Transaction(1, 1.0, "a")) == hash(Transaction(1, 1.0, "a"))
