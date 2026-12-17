#Write a Python program that accepts a list of integers from the user and: (a) removes duplicate elements while preserving the original order, (b) displays the second largest and second smallest elements, and (c) displays the list sorted in descending order without using the built-in sort() or sorted() functions.

numbers = list(map(int, input("Enter integers separated by spaces: ").split()))

# (a) Remove duplicates while preserving order
unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print("List after removing duplicates:", unique)

# (b) Find second largest and second smallest
if len(unique) >= 2:
    ascending = unique.copy()

    # Bubble sort in ascending order
    for i in range(len(ascending)):
        for j in range(len(ascending) - 1 - i):
            if ascending[j] > ascending[j + 1]:
                ascending[j], ascending[j + 1] = ascending[j + 1], ascending[j]

    if len(ascending) >= 2:
        print("Second Smallest:", ascending[1])
        print("Second Largest:", ascending[-2])

    # (c) Display in descending order
    descending = unique.copy()

    for i in range(len(descending)):
        for j in range(len(descending) - 1 - i):
            if descending[j] < descending[j + 1]:
                descending[j], descending[j + 1] = descending[j + 1], descending[j]

    print("Descending Order:", descending)

else:
    print("At least two distinct elements are required.")

    