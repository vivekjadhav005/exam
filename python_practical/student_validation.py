#Write a Python program that accepts the age and marks of a student. Create two custom exceptions: InvalidAgeException (age below 17 or above 60) and InvalidMarksException (marks outside 0 to 100). Raise them when the input is invalid, handle them using try-except, and display a suitable message in each case.

# Custom Exception for Invalid Age
class InvalidAgeException(Exception):
    pass

# Custom Exception for Invalid Marks
class InvalidMarksException(Exception):
    pass

try:
    age = int(input("Enter student age: "))
    marks = float(input("Enter student marks: "))

    if age < 17 or age > 60:
        raise InvalidAgeException("Age must be between 17 and 60!")

    if marks < 0 or marks > 100:
        raise InvalidMarksException("Marks must be between 0 and 100!")

    print("\nStudent Details")
    print("Age:", age)
    print("Marks:", marks)
    print("Valid Student Details!")

except InvalidAgeException as e:
    print("Invalid Age:", e)

except InvalidMarksException as e:
    print("Invalid Marks:", e)

except ValueError:
    print("Error: Please enter valid numeric values.")


    