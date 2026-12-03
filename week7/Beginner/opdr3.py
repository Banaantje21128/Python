while True:
    try:
        Number = int(input("Put in a number: "))
        break
    except ValueError:
        print("Invalid input")