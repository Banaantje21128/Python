try:
    Number = int(input("Give a number: "))
    print(10 / Number)
except ValueError:
    print("That is not a number.")
except ZeroDivisionError:
    print("Can't divide by zero")