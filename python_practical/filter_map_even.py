#Write a Python program to filter the even numbers from a list of 10 numbers using filter() and lambda, and then display the square of each using map().

# Filter even numbers and find their squares

numbers = []

for i in range(10):
    num = int(input("Enter a number: "))
    numbers.append(num)

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

squares = list(map(lambda x: x * x, even_numbers))

print("Even numbers:", even_numbers)
print("Squares of even numbers:", squares)

