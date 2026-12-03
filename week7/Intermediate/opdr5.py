while True:
    try:
        Number = int(input("Type a number: "))
        break
    except ValueError:
        print("That is not a number.")