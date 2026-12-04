"""Демонстрація роботи з незмінним банківським рахунком."""

from lab03.core import add_transaction, block_account
from lab03.model import Account, Transaction, make_meta


def run() -> None:
    """Запуск демонстраційного сценарію."""
    account = Account(
        id=1,
        owner="Захарчук Адріан",
        balance=0.0,
        transactions=(),
        flags=frozenset(),
        client_meta=make_meta(city="Львів"),
    )
    deposited = add_transaction(account, Transaction(1, 100.0, "поповнення"))
    withdrawn = add_transaction(deposited, Transaction(2, -30.0, "зняття"))
    blocked = block_account(withdrawn)

    print(f"Початковий баланс: {account.balance}")
    print(f"Після операцій: {withdrawn.balance}")
    print(f"Транзакцій: {len(withdrawn.transactions)}")
    print(f"Прапорці: {sorted(blocked.flags)}")
    print(f"Оригінал не змінено: {account.transactions == ()}")
