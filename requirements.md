
# Bank Account System

## Problem Statement
Build a simple banking system that allows users to 
create an account, deposit money, withdraw money, 
and check their balance.

## Requirements
- Create a bank account.
- Deposit money.
- Withdraw money.
- Retrieve the current balance.

## Clarifications and Assumptions
- Each account starts with a balance of zero.
- Balances and transaction amounts are measured in integer cents.
- Deposits and withdrawals accept only positive integers. Reject booleans, strings, and all other non-integer inputs.
- Withdrawing the exact balance succeeds and leaves zero cents. Larger withdrawals fail.
- Invalid transactions raise `ValueError`.
- Failed transactions must not change the balance.
- Store data in memory.

## Proposed Design

### BankAccount Class
Each instance represents one account and stores its balance internally in `self._balance`.

- `__init__()` sets the account's balance to zero.
- `deposit(amount)` validates the amount before adding it to the balance.
- `withdraw(amount)` validates the amount and checks available funds before subtracting it.
- `get_balance()` returns the current balance in cents.

## Implementation Plan
1. Implement the BankAccount class.
2. Validate transaction amounts.
3. Test normal operations and edge cases.
4. Extend functionality as new requirements arise.

## Test Cases

- Open two accounts and confirm both start at zero. Deposit into one and confirm the other still holds zero.
- Make a deposit, withdraw part of it, then withdraw the exact remaining balance. Check the balance after each step.
- Attempt to withdraw one cent more than the available balance.
- Try both deposits and withdrawals with zero, a negative integer, a fractional amount, a string, and a boolean.
- For every rejected transaction, assert that it raises `ValueError` and preserves the previous balance.
