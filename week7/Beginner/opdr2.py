try:
    Number = int(input("Give a number: "))
    Number2 = int(input("Give another number: "))
    print(Number / Number2)
except ValueError:
    print("That is not a number.")
except ZeroDivisionError:
    print("Can't divide by zero")