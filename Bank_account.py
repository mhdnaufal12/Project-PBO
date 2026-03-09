class BankAccount:
    
    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Jumlah deposit harus lebih dari 0")
        self._balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Jumlah penarikan harus lebih dari 0")
        if amount > self._balance:
            raise ValueError("Saldo tidak cukup")
        self._balance -= amount

    def transfer(self, amount: float, other_account):
        if amount <= 0:
            raise ValueError("Jumlah transfer harus lebih dari 0")
        if amount > self._balance:
            raise ValueError("Saldo tidak cukup untuk transfer")
        self._balance -= amount
        other_account.deposit(amount)

    def get_balance(self):
        return self._balance