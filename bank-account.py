class BankAccount():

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
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount can not be - or 0")
        elif amount > self.balance:
            raise ValueError("not enough!")
        else:
            self.balance -= amount
class SavingsAccount(BankAccount):
    def add_interest(self,rate):
        if rate <= 0:
            raise ValueError("rate must be positive")
        self.balance += self.balance * rate / 100
