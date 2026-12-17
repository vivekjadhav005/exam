#Explain try, except, else and finally blocks in exception handling with an example.

# Exception Handling using try, except, else and finally

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter valid numbers")

else:
    print("Division is:", result)

finally:
    print("Program completed")



    