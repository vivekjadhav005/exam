#Write a Python program to calculate the salary of employees using Hierarchical Inheritance. Class Employee will have employee ID and name, Class Manager will have basic salary and allowances, and Class Clerk will have basic salary and overtime amount.


# Hierarchical Inheritance

class Employee:
    def get_employee(self):
        self.emp_id = int(input("Enter Employee ID: "))
        self.name = input("Enter Employee Name: ")


class Manager(Employee):
    def calculate_salary(self):
        basic = float(input("Enter Basic Salary: "))
        allowances = float(input("Enter Allowances: "))

        total = basic + allowances

        print("\n--- Manager Salary ---")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Total Salary:", total)


class Clerk(Employee):
    def calculate_salary(self):
        basic = float(input("Enter Basic Salary: "))
        overtime = float(input("Enter Overtime Amount: "))

        total = basic + overtime

        print("\n--- Clerk Salary ---")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Total Salary:", total)


# Manager Object
m = Manager()
print("Enter Manager Details:")
m.get_employee()
m.calculate_salary()

# Clerk Object
c = Clerk()
print("\nEnter Clerk Details:")
c.get_employee()
c.calculate_salary()


