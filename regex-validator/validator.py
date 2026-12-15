import re

def is_valid_email(text):
    email = r"^[A-Za-z]\S+@\S+\.\S+$"
    if re.search(email, text):
        return True
    return False
def is_valid_phone(text):
    phone_number = r"^(\+98|0)?9(\d{9})$"
    if re.search(phone_number,text):
        return True
    return False
def is_valid_username(text):
    username = r"^[A-Za-z_][A-Za-z0-9_]{2,14}$"
    if re.search(username,text) :
        return True
    return False
def is_valid_date(text):
    date = r"^(\d{4})/(\d{2})/(\d{2})$"
    if re.search(date,text):
        return True
    return False
def is_valid_password(text):

    if re.search(r"[A-Z]",text) and re.search(r"[a-z]",text) and re.search(r"\d",text) and len(text) >= 8:
        return True
    return False

assert  is_valid_phone("09123456789") == True
assert  is_valid_phone("0912345678") == False
assert  is_valid_phone("xx09123456789") == False

if __name__ == "__main__":
    while True:
        print("""
        1.email
        2.username
        3.password
        4.date
        5.phone
        6.exit

        """)

        choice = input("enter your choice: ")
        if choice not in ("1", "2", "3", "4", "5", "6"):
            print("please enter a valid number")
            continue
        if choice == "1":
            email = input("enter your email: ")
            if is_valid_email(email):
                print("valid")
            else:
                print("invalid")
        if choice == "2":
            username = input("enter your username: ")
            if is_valid_username(username):
                print("valid")
            else:
                print("invalid")
        if choice == "3":
            password = input("enter your password: ")
            if is_valid_password(password):
                print("valid")
            else:
                print("invalid")
        if choice == "4":
            date = input("enter date: ")
            if is_valid_date(date):
                print("valid")
            else:
                print("invalid")
        if choice == "5":
            phone = input("enter yore phone: ")
            if is_valid_phone(phone):
                print("valid")
            else:
                print("invalid")
        if choice == "6":
            break
