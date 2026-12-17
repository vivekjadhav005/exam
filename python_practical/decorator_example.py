#Explain the concept of Decorator with a suitable example.

# Demonstrate Decorator

def my_decorator(func):
    def wrapper():
        print("Before calling function")
        func()
        print("After calling function")
    return wrapper

@my_decorator
def display():
    print("Hello, Welcome to Python")

display()

