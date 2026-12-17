#Create a base class Employee (emp_id, name, basic_salary) and a derived class Manager that adds a bonus attribute. Override a method calculate_salary() in the derived class (salary = basic + 20% HRA + bonus). Create objects of both classes in a list and display the salary slip of each using polymorphism.

class Employee:
    def __init__(self, emp_id, name, basic_salary):
        self.emp_id = emp_id
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        hra = self.basic_salary * 0.20
        return self.basic_salary + hra

    def display(self):
        print("\n--- Employee Salary Slip ---")
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Basic Salary:", self.basic_salary)
        print("Total Salary:", self.calculate_salary())


class Manager(Employee):
    def __init__(self, emp_id, name, basic_salary, bonus):
        super().__init__(emp_id, name, basic_salary)
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.basic_salary * 0.20
        return self.basic_salary + hra + self.bonus

    def display(self):
        super().display()
        print("Bonus:", self.bonus)


# Creating objects in a list
employees = [
    Employee(101, "Vivek", 20000),
    Manager(102, "Rahul", 30000, 5000)
]

# Display salary slips using polymorphism
for emp in employees:
    emp.display()

    