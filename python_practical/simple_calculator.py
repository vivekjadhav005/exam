#Write a Python program to build a simple calculator that accepts two numbers and an operator (+, -, *, /, //, %) from the user. Handle ValueError (invalid number), ZeroDivisionError and an invalid operator using try-except-else-finally blocks. The program must keep asking until the user chooses to exit.

while True:
    try:
        print("\n--- Simple Calculator ---")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Floor Division (//)")
        print("6. Modulus (%)")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '7':
            print("Thank you for using Calculator!")
            break

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        operator = input("Enter operator (+, -, *, /, //, %): ")

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            result = num1 / num2
        elif operator == '//':
            result = num1 // num2
        elif operator == '%':
            result = num1 % num2
        else:
            raise ValueError("Invalid operator!")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except ValueError as e:
        print("Error:", e)

    else:
        print("Result:", result)

    finally:
        print("Calculator operation completed.")


        