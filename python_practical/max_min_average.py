#Write a Python program to define a function that accepts a list of numbers and returns the maximum, minimum and average values.

def calculate(numbers):
    maximum = max(numbers)
    minimum = min(numbers)
    average = sum(numbers) / len(numbers)

    return maximum, minimum, average


# Accept list of numbers
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

# Function call
maximum, minimum, average = calculate(numbers)

# Display results
print("Maximum:", maximum)
print("Minimum:", minimum)
print("Average:", average)

