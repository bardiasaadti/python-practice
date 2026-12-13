import datetime


def is_it_even(f):
    now = datetime.datetime.now()
    minute = now.minute
    if minute % 2 == 0:
        f()
    else:
        print("hissss!")

def say_hello():
    print("hello, i'm here")

def say_bye():
    print("bye bye!")

is_it_even(say_hello)
is_it_even(say_bye)