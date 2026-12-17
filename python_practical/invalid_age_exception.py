#Write a Python program to create a user defined exception InvalidAgeError. Accept the age from the user and raise the exception if the age is less than 18 or greater than 60.

# User defined exception

class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18 or age > 60:
        raise InvalidAgeError("Age must be between 18 and 60")

    print("Valid Age")

except InvalidAgeError as e:
    print("Error:", e)

except ValueError:
    print("Please enter a valid age")

    