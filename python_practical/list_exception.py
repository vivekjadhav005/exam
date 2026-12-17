#Write a Python program that accepts a list of 5 numbers and an index from the user and displays the element at that index. Handle IndexError and ValueError using multiple except blocks.

# Handle IndexError and ValueError

try:
    numbers = []

    for i in range(5):
        num = int(input("Enter a number: "))
        numbers.append(num)

    index = int(input("Enter index: "))

    print("Element at index:", numbers[index])

except IndexError:
    print("Error: Index is out of range")

except ValueError:
    print("Error: Please enter a valid number")

    