from abstract_account import AbstractAccount
from exceptions import AccountFrozenError, InvalidOperationError, InsufficientFundsError
from math import isfinite

class BankAccount(AbstractAccount):
    def __init__(self, owner_name, balance=0, currency="RUB"):
        super().__init__(owner_name, balance)
        self.currency = currency

    def _check_status(self):
        if self.status != "active":
            raise AccountFrozenError("Счет не активен")

    def _check_amount(self, amount):
        if not isfinite(amount) or amount <= 0:
            raise InvalidOperationError("Сумма должна быть конечной и > 0")

    def deposit(self, amount):
        self._check_status()
        self._check_amount(amount)
        self._balance += amount

    def withdraw(self, amount):
        self._check_status()
        self._check_amount(amount)
        if amount > self._balance: raise InsufficientFundsError("Мало средств")
        self._balance -= amount

    def __str__(self):
        return f"[Счет] {self.owner} | ID: {self.account_id} | Баланс: {self._balance} {self.currency}"
