# Pull Request: Add BankAccount module with tests

## Title
feat: implement BankAccount class with full test coverage

## Target Branch
`main`

## Source Branch
`feature/bank-account`

---

## Summary

This pull request introduces a simple Python `BankAccount` class located in the `src/` directory, along with a complete pytest test suite. No third-party libraries are used.

---

## Files Added

| File | Description |
|------|-------------|
| `src/__init__.py` | Empty init file that makes `src/` a proper Python package |
| `src/bank_account.py` | `BankAccount` class with `deposit`, `withdraw`, and `balance` |
| `src/test_bank_account.py` | Pytest test suite covering all scenarios listed below |

---

## Implementation Details

### `src/bank_account.py` — `BankAccount` class

- `__init__(initial_balance=0)` — initialises the account; raises `ValueError` if the starting balance is negative
- `balance` (property) — returns the current balance (read-only)
- `deposit(amount)` — adds `amount` to the balance; raises `ValueError` if `amount <= 0`
- `withdraw(amount)` — subtracts `amount` from the balance; raises `ValueError` if `amount <= 0` or if the withdrawal would cause an overdraft

Every method has a docstring. No third-party libraries are used.

---

## Test Scenarios Covered (`src/test_bank_account.py`)

| Test | Description |
|------|-------------|
| `test_initial_balance_is_zero` | A new `BankAccount()` with no arguments starts at balance 0 |
| `test_successful_deposit` | Depositing a positive amount correctly increases the balance |
| `test_successful_withdrawal` | Withdrawing a valid amount correctly decreases the balance |
| `test_balance_after_multiple_operations` | Net balance is correct after several deposits and withdrawals |
| `test_valueerror_on_negative_deposit` | Depositing a negative amount raises `ValueError` |
| `test_valueerror_on_zero_deposit` | Depositing zero raises `ValueError` |
| `test_valueerror_on_negative_withdrawal` | Withdrawing a negative amount raises `ValueError` |
| `test_valueerror_on_zero_withdrawal` | Withdrawing zero raises `ValueError` |
| `test_valueerror_on_overdraft_withdrawal` | Withdrawing more than the available balance raises `ValueError` |

**All 9 tests pass** (`pytest src/test_bank_account.py` → 9 passed in 0.02s).

---

## Checklist

- [x] All code lives under `src/`
- [x] Test file is named `test_bank_account.py`
- [x] `ValueError` raised for negative deposits and overdraft withdrawals
- [x] Every method has a docstring
- [x] No third-party libraries used
- [x] No CLI or web interface
- [x] Single directory structure (`src/` only)
