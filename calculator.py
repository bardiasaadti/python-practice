def sum_num(num1, num2):
    return num1 + num2
def minus_num(num1, num2):
    return num1 - num2
def cross_num(num1, num2):
    return num1 * num2
def divide_num(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        return "number can not devided by zero"

while True:
    print("""
    1.+
    2.-
    3.*
    4./
    5.exit
    """)

    choice = input("enter your choice: ")
    if choice not in ("1", "2", "3", "4", "5"):
        print("your choice is not exist!")
        continue
    elif choice == "5":
        print("bye!")
        break
    try:
        num_1 = float(input("num1: "))
        num_2 = float(input("num2: "))
    except ValueError:
        print("please enter a valid number: ")
        continue
    if choice == "1":
        print(sum_num(num_1, num_2))
    elif choice == "2":
        print(minus_num(num_1, num_2))
    elif choice == "3":
        print(cross_num(num_1, num_2))
    elif choice == "4":
        print(divide_num(num_1, num_2))







