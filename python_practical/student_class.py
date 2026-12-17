#Create a class Student with a constructor (__init__) that accepts roll_no, name and marks of three subjects. Add methods to calculate total, percentage and grade. Use a class variable to count the number of objects created, a static method to display the college name, and overload the + operator to compare two students' totals.


class Student:

    count = 0
    college_name = "D. Y. Patil College"

    def __init__(self, roll_no, name, m1, m2, m3):
        self.roll_no = roll_no
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
        Student.count += 1

    def calculate_total(self):
        return self.m1 + self.m2 + self.m3

    def calculate_percentage(self):
        return self.calculate_total() / 3

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 75:
            return "Distinction"
        elif percentage >= 60:
            return "First Class"
        elif percentage >= 50:
            return "Second Class"
        elif percentage >= 40:
            return "Pass"
        else:
            return "Fail"

    @staticmethod
    def display_college():
        print("College Name:", Student.college_name)

    # Operator overloading
    def __add__(self, other):
        return self.calculate_total() > other.calculate_total()


# Creating student objects
s1 = Student(101, "Vivek", 80, 85, 90)
s2 = Student(102, "Rahul", 70, 75, 80)

# Display first student details
print("--- Student 1 Details ---")
print("Roll No:", s1.roll_no)
print("Name:", s1.name)
print("Total:", s1.calculate_total())
print("Percentage:", s1.calculate_percentage())
print("Grade:", s1.calculate_grade())

# Display second student details
print("\n--- Student 2 Details ---")
print("Roll No:", s2.roll_no)
print("Name:", s2.name)
print("Total:", s2.calculate_total())
print("Percentage:", s2.calculate_percentage())
print("Grade:", s2.calculate_grade())

# Compare totals using + operator
print("\nStudent 1 has higher total:", s1 + s2)

# Display object count
print("Total Objects Created:", Student.count)

# Display college name
Student.display_college()


