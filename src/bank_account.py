class BankAccount:
    """A simple bank account supporting deposits, withdrawals, and balance inquiry."""

    def __init__(self, initial_balance=0):
        """Initialise the account with an optional starting balance.

        Args:
            initial_balance (int | float): Starting balance for the account.
                Defaults to 0.

        Raises:
            ValueError: If initial_balance is negative.
        """
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self._balance = initial_balance

    @property
    def balance(self):
        """Return the current account balance.

        Returns:
            int | float: The current balance.
        """
        return self._balance

    def deposit(self, amount):
        """Add the given amount to the account balance.

        Args:
            amount (int | float): The amount to deposit. Must be greater than zero.

        Raises:
            ValueError: If amount is zero or negative.
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self._balance += amount

    def withdraw(self, amount):
        """Subtract the given amount from the account balance.

        Args:
            amount (int | float): The amount to withdraw. Must be greater than zero
                and must not exceed the current balance.

        Raises:
            ValueError: If amount is zero or negative.
            ValueError: If amount exceeds the current balance (overdraft).
        """
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self._balance:
            raise ValueError(
                f"Insufficient funds: cannot withdraw {amount} from a balance of {self._balance}."
            )
        self._balance -= amount
