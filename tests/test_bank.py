import pytest

from bank import BankAccount


def test_accounts_start_at_zero_and_have_independent_balances():
    first_account = BankAccount()
    second_account = BankAccount()
    assert first_account.get_balance() == 0
    assert second_account.get_balance() == 0

    first_account.deposit(1)
    assert first_account.get_balance() == 1
    assert second_account.get_balance() == 0


def test_balance_after_each_transaction():
    account = BankAccount()
    account.deposit(100)
    assert account.get_balance() == 100

    account.deposit(25)
    assert account.get_balance() == 125

    account.withdraw(124)
    assert account.get_balance() == 1

    account.withdraw(1)
    assert account.get_balance() == 0


@pytest.mark.parametrize("starting_balance", [0, 100])
def test_one_cent_overdraft_preserves_balance(starting_balance):
    account = BankAccount()
    if starting_balance:
        account.deposit(starting_balance)

    with pytest.raises(ValueError):
        account.withdraw(starting_balance + 1)

    assert account.get_balance() == starting_balance


@pytest.mark.parametrize("transaction", [BankAccount.deposit, BankAccount.withdraw])
@pytest.mark.parametrize("invalid_amount", [0, -1, 1.5, 1.0, "1", True, False, None])
def test_invalid_transaction_preserves_balance(transaction, invalid_amount):
    account = BankAccount()
    account.deposit(100)

    with pytest.raises(ValueError):
        transaction(account, invalid_amount)

    assert account.get_balance() == 100
