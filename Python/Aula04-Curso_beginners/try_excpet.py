try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    result = a / b
except ZeroDivisionError:
    if b == 0:
        print("You can't divide by zero!")
except ValueError:
    print("Invalid input! Please enter a valid number.")
else:
    print(f"The result is: {result}")