#Write a Python program that accepts two numbers from the user and displays their division. Handle ZeroDivisionError and ValueError using try, except, else and finally blocks.
# Division using try, except, else and finally

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    result = a / b

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except ValueError:
    print("Error: Please enter valid numbers")

else:
    print("Division is:", result)

finally:
    print("Program execution completed")
    