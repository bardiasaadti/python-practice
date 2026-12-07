class BankAccount():
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def show_balance(self):
        return f"{self.owner} : {self.balance}"
    def deposit(self, amount):
        if amount <= 0:
            print("balance not changed")
        else:
            self.balance = self.balance + amount
            print("done.")
    def withdraw(self,amount):
        if amount <= 0:
            print("balance not changed")
        elif amount > self.balance:
            print("not enough!")
        else:
            self.balance = self.balance - amount
            print("done!")

class SavingAccount(BankAccount):
    def add_interest(self,rate):
        if rate <= 0:
            print("enter a positive rate")
        else:
            self.balance = self.balance + (((self.balance)*rate)/100)


s= SavingAccount("bardia", 90)
s.add_interest(5)
print(s.show_balance())