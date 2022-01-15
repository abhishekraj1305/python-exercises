try:
    number = int(input("Enter a number: "))
    print(100 / number)
except (ValueError, ZeroDivisionError):
    print("Invalid input")
