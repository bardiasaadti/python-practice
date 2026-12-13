import datetime


def run_on_even(f):
    def wrapper():
        now = datetime.datetime.now()
        minute = now.minute
        if minute % 2 == 0:
            f()
        else:
            print("hissss!")
    return wrapper

@run_on_even
def say_hello():
    print("hello, i'm here")
@run_on_even
def say_bye():
    print("bye bye!")

say_hello()
say_bye()