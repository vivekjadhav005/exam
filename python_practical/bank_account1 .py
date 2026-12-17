#Create a class BankAccount with attributes account_no, holder_name and balance. Implement methods deposit(), withdraw() and display(). The withdraw() method must not allow the balance to fall below Rs. 1000. Create two objects, perform transactions on them and display the final details.

class BankAccount:

    def __init__(self, account_no, holder_name, balance):
        self.account_no = account_no
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited:", amount)

    def withdraw(self, amount):
        if self.balance - amount >= 1000:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Insufficient Balance! Minimum balance of Rs. 1000 must be maintained.")

    def display(self):
        print("\n--- Account Details ---")
        print("Account Number:", self.account_no)
        print("Holder Name:", self.holder_name)
        print("Balance: Rs.", self.balance)


# Creating two objects
acc1 = BankAccount(101, "Vivek", 5000)
acc2 = BankAccount(102, "Rahul", 8000)

# Transactions on first account
acc1.deposit(2000)
acc1.withdraw(3000)

# Transactions on second account
acc2.deposit(1000)
acc2.withdraw(8500)

# Display final details
acc1.display()
acc2.display()


