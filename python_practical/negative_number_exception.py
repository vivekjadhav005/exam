#Write a Python program to accept a number from the user. Raise a user defined exception NegativeNumberError if the number is negative, otherwise display its square root.

import math

# User defined exception

class NegativeNumberError(Exception):
    pass

try:
    num = float(input("Enter a number: "))

    if num < 0:
        raise NegativeNumberError("Negative number is not allowed")

    print("Square root is:", math.sqrt(num))

except NegativeNumberError as e:
    print("Error:", e)

except ValueError:
    print("Please enter a valid number")

    