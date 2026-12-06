import uuid
from decimal import Decimal


class BankError(Exception):
    """Base class for all bank exceptions."""

    pass


class InsufficientFundsError(BankError):
    """Raised when an account has insufficient funds."""

    pass


class WithdrawalLimitError(BankError):
    """Raised when a withdrawal exceeds the limit."""

    pass


class AccountNotFoundError(BankError):
    """Raised when an account is not found."""

    pass


class Account:
    """A bank account."""

    def __init__(self, owner):
        self.owner = owner
        self.account_number = uuid.uuid4()
        self.balance = 0
        self.transactions = []

    def deposit(self, amount: Decimal | int | str | float):
        amount = Decimal(str(amount))
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount
        self.transactions.append(f"Deposited {amount}")
        return self.balance

    def withdraw(self, amount: Decimal | int | str | float):
        amount = Decimal(str(amount))
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient funds")
        self.balance -= amount
        self.transactions.append(f"Withdrew {amount}")
        return self.balance

    def __str__(self):
        kind = type(self).__name__.removesuffix("Account")
        return f"{kind} #{self.account_number} ({self.owner}): ${self.balance:,.2f}"

    def __eq__(self, other):
        if not isinstance(other, Account):
            return NotImplemented
        return self.account_number == other.account_number

    def __repr__(self):
        return (
            f"{type(self).__name__}("
            f"owner={self.owner!r}, "
            f"account_number={self.account_number!r}, "
            f"balance={self.balance!r})"
        )


class SavingsAccount(Account):
    """A savings account."""

    def __init__(self, owner, interest_rate=Decimal("0.02")):
        super().__init__(owner)
        self.interest_rate = Decimal(str(interest_rate))
        self._withdrawals_this_month = 0

    def withdraw(self, amount: Decimal | int | str | float):
        amount = Decimal(str(amount))
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient funds")
        if self._withdrawals_this_month >= 3:
            raise WithdrawalLimitError("Withdrawal limit reached")
        balance = super().withdraw(amount)
        self._withdrawals_this_month += 1
        return balance

    def add_interest(self):
        self.balance += self.balance * self.interest_rate
        return self.balance
