#Write a Python program to reverse a list without using the reverse() function or slicing.


# Reverse a list without using reverse() or slicing

n = int(input("Enter number of elements: "))

lst = []

for i in range(n):
    num = int(input("Enter element: "))
    lst.append(num)

reversed_list = []

for i in range(n - 1, -1, -1):
    reversed_list.append(lst[i])

print("Original List:", lst)
print("Reversed List:", reversed_list)


