#Write a Python program to create a user defined exception InsufficientBalanceError. Simulate an ATM withdrawal and raise the exception if the withdrawal amount is greater than the available balance

class InsufficientBalanceError(Exception):
    pass

balance = 5000

try:
    print("Welcome to ATM")
    print("Available Balance:", balance)

    amount = float(input("Enter withdrawal amount: "))

    if amount > balance:
        raise InsufficientBalanceError("Insufficient Balance!")

    balance = balance - amount

    print("Withdrawal Successful!")
    print("Remaining Balance:", balance)

except InsufficientBalanceError as e:
    print("Error:", e)

except ValueError:
    print("Please enter a valid amount.")

    