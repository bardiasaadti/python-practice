class BankAccount():

    def __init__(self,owner, balance=0):
        self.owner = owner
        self.balance = balance
    def show_amount(self):
        print(f"{self.owner} : {self.balance}")
    def deposit(self,amount):
        if amount <= 0:
            print("please enter a positive number.")
            return
        else:
            self.balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            print("amount can not be - or 0")
            return
        elif amount > self.balance:
            print("not enough!")
            return
        else:
            self.balance -= amount
class SavingsAccount(BankAccount):
    def add_interest(self,rate):
        if rate <= 0:
            print("rate can not be - or 0")
            return
        self.balance += self.balance * rate / 100
            