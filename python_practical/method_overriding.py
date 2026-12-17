#Explain the concept of method overriding with a suitable example.

# Method Overriding Example

class Parent:
    def display(self):
        print("This is Parent Class")


class Child(Parent):
    def display(self):
        print("This is Child Class")


p = Parent()
c = Child()

p.display()
c.display()


