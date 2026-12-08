class BankAccount:
    """An in-memory account with a balance measured in cents."""

    def __init__(self) -> None:
        self._balance = 0

    def deposit(self, amount: int) -> None:
        self._validate_amount(amount)
        self._balance += amount

    def withdraw(self, amount: int) -> None:
        self._validate_amount(amount)
        if amount > self._balance:
            raise ValueError("Withdrawal exceeds the available balance.")
        self._balance -= amount

    def get_balance(self) -> int:
        return self._balance

    @staticmethod
    def _validate_amount(amount: int) -> None:
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError("Amount must be a positive integer in cents.")
