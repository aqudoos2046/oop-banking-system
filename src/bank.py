from datetime import date

class Account:

    def __init__(self, account_id, owner):
        self.account_id = account_id
        self.owner = owner
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount
        self.history.append(("deposit", amount, self.balance))

    def withdraw(self, amount):
        raise NotImplementedError


class SavingsAccount(Account):

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self.history.append(("withdraw", amount, self.balance))


class CurrentAccount(Account):

    def __init__(self, account_id, owner, overdraft=5000):
        super().__init__(account_id, owner)
        self.overdraft = overdraft

    def withdraw(self, amount):
        if self.balance - amount < -self.overdraft:
            raise ValueError("Overdraft exceeded")
        self.balance -= amount
        self.history.append(("withdraw", amount, self.balance))


class Bank:

    def __init__(self):
        self.accounts = {}

    def open_account(self, account):
        if account.account_id in self.accounts:
            raise ValueError("Account exists")
        self.accounts[account.account_id] = account

    def transfer(self, from_id, to_id, amount):
        if from_id == to_id:
            raise ValueError("Cannot transfer to same account")
        from_acc = self.accounts[from_id]
        to_acc = self.accounts[to_id]
        from_acc.withdraw(amount)
        to_acc.deposit(amount)