#Write a Python program using lambda and map() to calculate the square of each number in a list. Display the original and resulting lists.

numbers = [1, 2, 3, 4, 5]

# Calculate square using lambda and map()
squares = list(map(lambda x: x * x, numbers))

# Display results
print("Original List:", numbers)
print("Square List:", squares)


