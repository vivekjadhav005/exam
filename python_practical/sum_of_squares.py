#Write a Python program to find the sum of squares of the elements of a list using reduce() and lambda function.

from functools import reduce

# Find sum of squares of list elements

numbers = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    numbers.append(num)

result = reduce(lambda x, y: x + y*y, numbers, 0)

print("List:", numbers)
print("Sum of squares:", result)

