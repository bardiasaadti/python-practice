class BankAccount():

    def __init__(self):
        self.bank_account = []
    def add_account(self,owner, amount):
        new_client = {"owner": owner, "amount": int(amount)}
        self.bank_account.append(new_client)
    def show_amount(self,owner):
        for name in self.bank_account:
            if name["owner"] == owner:
                print(f"{name["owner"]} : {name["amount"]}")
                return
        print("the account doesn't exist!")
    def deposit(self,owner,amount):
        for name in self.bank_account:
            if name["owner"] == owner:
                name["amount"] += amount
                print("deposit to your account.")
                return
        print("the account doesn't exist!")
    def withdraw(self,owner, amount):
        for name in self.bank_account:
            if amount > name["amount"] and name["owner"] == owner :
                print(f"please enter a lowest amount\n"
                      f"your account has {name["amount"]}")
                return
            elif amount <= name["amount"] and name["owner"] == owner:
                    name["amount"] -= amount
                    print("withdraw from your account.")
                    return
        print("the account doesn't exist!")



bank = BankAccount()

while True:
    print("""
            1.add account
            2.show amount
            3.deposit
            4.withdraw
            5.exit""")
    choice = input("enter your choice: ")
    if choice not in ("1", "2", "3", "4", "5"):
        print("please enter a valid number")
        continue
    if choice == "1":
        try:
            name = input("enter your name: ")
            money = int(input("enter amount: "))
            if money <= 0:
                print("please enter a positive number")
                continue
            bank.add_account(name, money)
            print("added!")
        except ValueError:
            print("enter a valid amount")
    if choice == "2":
        name = input("enter your name: ")
        bank.show_amount(name)
    if choice == "3":
        try:
            name = input("enter your name: ")
            money = int(input("enter amount: "))
            if money <= 0:
                print("please enter a positive number")
                continue
            bank.deposit(name, money)
        except ValueError:
            print("enter a valid amount")

    if choice == "4":
        try:
            name = input("enter your name: ")
            money = int(input("enter amount: "))
            if money <= 0:
                print("please enter a positive number")
                continue
            bank.withdraw(name, money)
        except ValueError:
            print("enter a valid amount")
    if choice == "5":
        break





