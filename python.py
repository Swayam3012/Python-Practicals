class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def show_balance(self):
        print(self.owner, self.balance)


account = BankAccount("Rohan", 1200)
account.deposit(350)
account.show_balance()
