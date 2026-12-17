#Write a Python program to calculate the result of a student using Multilevel Inheritance. Class Person will have roll number and name, Class Student will have marks of three subjects, and Class Result will calculate total, percentage and grade.

# Multilevel Inheritance

class Person:
    def get_person(self):
        self.roll_no = int(input("Enter Roll Number: "))
        self.name = input("Enter Student Name: ")


class Student(Person):
    def get_marks(self):
        self.m1 = float(input("Enter marks of Subject 1: "))
        self.m2 = float(input("Enter marks of Subject 2: "))
        self.m3 = float(input("Enter marks of Subject 3: "))


class Result(Student):
    def calculate(self):
        total = self.m1 + self.m2 + self.m3
        percentage = total / 3

        print("\n--- Student Result ---")
        print("Roll Number:", self.roll_no)
        print("Name:", self.name)
        print("Total Marks:", total)
        print("Percentage:", percentage)

        if percentage >= 75:
            print("Grade: Distinction")
        elif percentage >= 60:
            print("Grade: First Class")
        elif percentage >= 40:
            print("Grade: Pass")
        else:
            print("Grade: Fail")


r = Result()
r.get_person()
r.get_marks()
r.calculate()


