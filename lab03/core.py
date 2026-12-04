"""Pure-оновлення рахунку: кожна функція повертає новий Account."""

from __future__ import annotations

from dataclasses import replace

from lab03.model import Account, Transaction


def add_transaction(account: Account, transaction: Transaction) -> Account:
    """Додає транзакцію та оновлює баланс."""
    if "blocked" in account.flags:
        raise ValueError("Рахунок заблоковано.")
    return replace(
        account,
        balance=account.balance + transaction.amount,
        transactions=account.transactions + (transaction,),
    )


def add_flag(account: Account, flag: str) -> Account:
    """Додає прапорець до рахунку."""
    return replace(account, flags=account.flags | frozenset({flag}))


def block_account(account: Account) -> Account:
    """Блокує рахунок."""
    return add_flag(account, "blocked")


def unblock_account(account: Account) -> Account:
    """Знімає блокування рахунку."""
    return replace(account, flags=account.flags - frozenset({"blocked"}))
