# Track: Personal Banking System
# Build every part in this one file.

# BankAccount
# TODO: BankAccount(account_number, owner, balance=0) stores all three values
class BankAccount:
        def __init__(self,account_number, owner, balance=0):
                self.account_number = account_number
                self.owner = owner
                self.balance = balance
# TODO: deposit(amount) adds to balance
        def deposit(self, amount):
               return amount + self.balance
# TODO: withdraw(amount) takes from balance
        def withdraw(self, amount):
                return amount - self.balance
# TODO: rename(new_owner) raises ValueError for a blank owner, then saves the stripped owner
        def rename(self, new_owner):
                if not new_owner.strip():
                        raise ValueError("Name cannot be empty")
                self.new_owner = new_owner.strip()

# TODO: __str__ returns "A001 Ana Reyes (PHP 5,000)"
        def __str__(self):
            return  f"{self.account_number}, {self.owner}, {self.balance}"

ana = BankAccount("A001", "Ana Reyes", 5000)  # TODO: BankAccount("A001", "Ana Reyes", 5000)
ben = BankAccount("A002", "Ben Cruz", 1200)  # TODO: BankAccount("A002", "Ben Cruz", 1200)

#ana.withdraw(1000)
#ana.deposit(500)
#ana.rename("Ana R. Reyes")

ana.withdraw(1000)
ana.deposit(500)
ana.rename("Ana R. Reyes")

print(ana)
print(ben)
