#Write a Python program to create an abstract class BankAccount with abstract methods deposit() and withdraw(). Derive a class SavingsAccount from it and display the account details.

# Abstract Class BankAccount

from abc import ABC, abstractmethod

class BankAccount(ABC):

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass


class SavingsAccount(BankAccount):

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def display(self):
        print("\n--- Account Details ---")
        print("Account Holder:", self.name)
        print("Current Balance:", self.balance)


# Create object
account = SavingsAccount("Vivek", 10000)

account.deposit(2000)
account.withdraw(3000)
account.display()


