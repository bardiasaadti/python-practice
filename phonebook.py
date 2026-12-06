import json
def save():
    with open("contacts.json", "w") as f:
        json.dump(phone_book, f)
def load():
    try:
        with open("contacts.json", "r") as f:
            return json.load(f)

    except FileNotFoundError:
        return {}
phone_book = load()

def add_contact(name,phone):
    phone_book[name] = phone
    save()
    print("Contact added successfully")
def search(name):
    if name in phone_book:
        print(f"founded\n"
              f"{name} : {phone_book[name]}")
    else:
        print("not found")
def delete_contact(name):
    if name in phone_book:
        del phone_book[name]
        save()
        print("Contact deleted successfully")
    else:
        print("Contact not found")



def show_all():
    for name, phone in phone_book.items():
        print(f"{name} : {phone}")

while True:
    print("""
    1.add contact
    2.search
    3.show all
    4.delete contact
    5.exit
    """)
    choice = input("Enter choice: ")
    if not choice.isdigit():
        print("Invalid choice")
        continue
    elif int(choice) == 1:
        n_name = input("Enter name: ")
        n_phone = input("Enter phone: ")
        add_contact(n_name, n_phone)
    elif int(choice) == 2:
        s_name = input("Enter name: ")
        search(s_name)
    elif int(choice) == 3:
        show_all()
    elif int(choice) == 4:
        delete_contact(input("Enter name: "))
    elif int(choice) == 5:
        break




