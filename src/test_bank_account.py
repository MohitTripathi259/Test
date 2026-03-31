"""Pytest test suite for the BankAccount class."""

import pytest
from bank_account import BankAccount


def test_initial_balance_is_zero():
    """A newly created BankAccount with no arguments should have a balance of zero."""
    account = BankAccount()
    assert account.balance == 0


def test_successful_deposit():
    """Depositing a positive amount should increase the balance by that amount."""
    account = BankAccount()
    account.deposit(100)
    assert account.balance == 100


def test_successful_withdrawal():
    """Withdrawing a valid positive amount should decrease the balance accordingly."""
    account = BankAccount(200)
    account.withdraw(50)
    assert account.balance == 150


def test_balance_after_multiple_operations():
    """Balance should reflect the net result of several deposits and withdrawals."""
    account = BankAccount()
    account.deposit(500)
    account.deposit(200)
    account.withdraw(100)
    account.withdraw(50)
    assert account.balance == 550


def test_valueerror_on_negative_deposit():
    """Depositing a negative amount should raise ValueError."""
    account = BankAccount()
    with pytest.raises(ValueError):
        account.deposit(-10)


def test_valueerror_on_zero_deposit():
    """Depositing zero should raise ValueError."""
    account = BankAccount()
    with pytest.raises(ValueError):
        account.deposit(0)


def test_valueerror_on_negative_withdrawal():
    """Withdrawing a negative amount should raise ValueError."""
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.withdraw(-5)


def test_valueerror_on_zero_withdrawal():
    """Withdrawing zero should raise ValueError."""
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.withdraw(0)


def test_valueerror_on_overdraft_withdrawal():
    """Withdrawing more than the current balance should raise ValueError."""
    account = BankAccount(50)
    with pytest.raises(ValueError):
        account.withdraw(100)
