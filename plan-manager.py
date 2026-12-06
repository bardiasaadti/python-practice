import json

def save():
    with open("plans.json", "w") as f:
        json.dump(plan_book,f)
def load():
    try:
        with open("plans.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


plan_book = load()

def add_plan(plan, time):
    plan_book[plan]= time
    save()
    print("plan added succesfully")
def del_plan(name):
    if name in plan_book:
        del plan_book[name]
        save()
        print("plan deleted succesfully")
    else:
        print("not founded")
def search_plan(name):
    if name in plan_book:
        print(f"founded\n"
              f"{name} : {plan_book[name]}")
    else:
        print("not found")
def show_all():
    for plan, time in plan_book.items():
        print(f"{plan} : {time}")

while True:
    print("""1.add plan
2.delete plan
3.search plan
4.show all
5.exit""")
    choice = input("enter your choice: ")
    if not choice.isdigit():
        print("invalid choice")
        continue

    elif int(choice) == 1:
        new_plan = input("enter your plan: ")
        new_time = input("enter your time: ")
        add_plan(new_plan,new_time)
    elif int(choice) == 2:
        delete_plan = input("what plan do you want to delete?")
        del_plan(delete_plan)
    elif int(choice) == 3:
        s_name = input("what plan do yuo searching for?")
        search_plan(s_name)
    elif int(choice) == 4:
        show_all()
    elif int(choice) == 5:
        break












