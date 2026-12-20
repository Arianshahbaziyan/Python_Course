class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


class SavingAccount(BankAccount):
    def add_interest(self, rate):
        interest = self.get_balance() * rate / 100
        self.deposit(interest)
        print(f"Interest added: {interest}")


class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= self.get_balance():
            self.deposit(-amount)
            print(f"{amount} withdrawn.")
        else:
            print("Insufficient balance!")


s = SavingAccount("Arian", 2000)
s.add_interest(5)
print("New balance:", s.get_balance())

c = CurrentAccount("Ashkan", 1000)
c.withdraw(300)
print("Remaining:", c.get_balance())
