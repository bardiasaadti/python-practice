class BankAccount:

    def __init__(self,owner, balance=0):
        self.owner = owner
        self.balance = balance
    def show_amount(self):
        print(f"{self.owner} : {self.balance}")
    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("please enter a positive number.")
        else:
            self.balance += amount
            print("deposit status: done!")
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount can not be - or 0")
        elif amount > self.balance:
            raise ValueError("not enough!")
        else:
            self.balance -= amount
            print("withdraw status: done!")
    def __str__(self):
        return f"{self.owner} : {self.balance}"
class SavingsAccount(BankAccount):
    def add_interest(self,rate):
        if rate <= 0:
            raise ValueError("rate must be positive")
        self.balance += self.balance * rate / 100

class Bank:
    def __init__(self):
        self.accounts = []
    def add_account(self,owner,amount,saving=False):
        if saving:
            account = SavingsAccount(owner,amount)
        else:
            account = BankAccount(owner,amount)
        self.accounts.append(account)
    def find_account(self,owner):
        for account in self.accounts:
            if account.owner == owner:
                return account
        raise ValueError("not found!")

bank = Bank()

while True:

    print("""
       1.add account----2.deposit
       3.withdraw----4.find account
       5.count rate----6.show accounts
       7.exit""")
    choice = input("enter your choice: ")
    if choice not in ("1", "2", "3", "4", "5", "6", "7"):
        print("please enter a valid number")
        continue
    if choice == "1":
        try:
            name = input("enter your name: ")
            amount = int(input("enter amount: "))
            kind = input("saving account? (y/n): ")
            bank.add_account(name, amount, kind=="y")
            print("added!")
        except ValueError as e:
            print(e)
    if choice == "2":
        try:
            name = input("enter your name: ")
            amount = int(input("enter amount: "))
            acc = bank.find_account(name)
            acc.deposit(amount)

        except ValueError as e:
            print(e)
    if choice == "3":
        try:
            name = input("enter your name: ")
            amount = int(input("enter amount: "))
            acc = bank.find_account(name)
            acc.withdraw(amount)

        except ValueError as e:
            print(e)

    if choice == "4":
        try:
            name = input("enter your name: ")
            acc = bank.find_account(name)
            print(acc)
        except ValueError as e:
            print(e)
    if choice == "5":
        try:
            name = input("enter your name: ")
            rate = input("enter rate: ")
            acc = bank.find_account(name)
            if isinstance(acc, SavingsAccount):
                acc.add_interest(rate)
                print("interest added!")
            else:
                print("this is not a saving account")
        except ValueError as e:
            print(e)


    if choice == "6":
        if len(bank.accounts) == 0:
            print("no account added")
        else:
            for acc in bank.accounts:
                acc.show_amount()
    if choice == "7":
        break





