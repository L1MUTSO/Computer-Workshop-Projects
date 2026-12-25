class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.is_active = True
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is blocked")
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    def __eq__(self, other):
        return self.balance == other.balance

    def __lt__(self, other):
        return self.balance < other.balance

    def __add__(self, other):
        name = f"{self.owner} & {other.owner}"
        return BankAccount(name, self.balance + other.balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():
    account = BankAccount("Mahan", 5000)
    print(account)

    account.deposit(2000)
    account.withdraw(1000)
    print(account.history)
    print(len(account))

    try:
        account.balance = -500
    except ValueError as e:
        print(e)

    acc2 = BankAccount("Danial", 3000)

    print(account == acc2)
    print(account > acc2)

    acc3 = account + acc2
    print(acc3)

    account += 1000
    print(account[0])
    print(repr(account))

    try:
        account.withdraw(50000)
    except ValueError as e:
        print(e)

    account.close_account()
    try:
        account.deposit(500)
    except ValueError as e:
        print(e)

    print(float(account))

    if account:
        print("Account is active and has balance")
    else:
        print("Account is inactive or empty")


main()