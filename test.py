def divide(a, b):
    result = a / b
    return result


result_divide = False


while True:
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        print("result: ",divide(num1, num2))
        result_divide = True
        if result_divide == True:
            break
    except ValueError:
        print("please enter a valid value")
    except ZeroDivisionError:
        print("not zero")
    finally:
        print("done")




