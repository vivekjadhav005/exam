#Write a Python program that takes a list of numbers and uses list comprehension to create: (a) a list of squares of all even numbers, (b) a list of all prime numbers, and (c) a flattened list from a given nested list such as [[1, 2], [3, 4, 5], [6]]. Display all three results.

# Accept a list of numbers
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

# (a) Squares of even numbers
even_squares = [n ** 2 for n in numbers if n % 2 == 0]

# (b) Prime numbers
primes = [
    n for n in numbers
    if n > 1 and all(n % i != 0 for i in range(2, int(n ** 0.5) + 1))
]

# (c) Flatten a nested list
nested_list = [[1, 2], [3, 4, 5], [6]]
flattened_list = [num for sublist in nested_list for num in sublist]

# Display results
print("Squares of even numbers:", even_squares)
print("Prime numbers:", primes)
print("Flattened list:", flattened_list)


