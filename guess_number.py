import random

secret = random.randint(0,100)
tries = 0
won = False
while tries <4:
    tries += 1
    my_number = input("enter your number: ")
    if not my_number.isdigit():
        print("please enter number not string!")
        continue
    if int(my_number) == secret:
        print("you won!")
        won = True
    elif int(my_number) < secret:
        print("your guess is too low.")
    else:
        print("your guess is too high.")
if won == False:
    print("you lost!")