import json




def save():
    with open("expenses.json", "w") as f:
        json.dump(expenses,f)
def load():
    try:
        with open("expenses.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

expenses = load()
def add_expenses():
    try:
        amount = float(input("enter amount: "))
    except ValueError:
        print("enter valid amount")
        return

    category = input("enter category: ")
    note = input("add note: ")
    expense = {
        "amount" : amount,
        "category" : category,
        "note" : note
    }

    expenses.append(expense)
    print("added succesfully")
    save()
def show_all():
    for e in expenses:
        print(f"{e["amount"]} | {e["category"]} | {e["note"]}")

def total_amount():
    total_a = 0
    for t in expenses:
        total_a += t["amount"]
    print(f"total:{total_a:.2f}")










while True:
    print("""
1.add expense
2.show all
3.total
4.exit
""")
    choice = input("enter your choice: ")
    if choice == "1":
        add_expenses()
    elif choice == "2":
        show_all()
    elif choice == "3":
        total_amount()
    elif choice == "4":
        break



