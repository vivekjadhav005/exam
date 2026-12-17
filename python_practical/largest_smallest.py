#Write a Python program to find the largest and smallest element in a list.

# Find largest and smallest element in a list

n = int(input("Enter number of elements: "))

lst = []

for i in range(n):
    num = int(input("Enter element: "))
    lst.append(num)

largest = lst[0]
smallest = lst[0]

for num in lst:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

print("List:", lst)
print("Largest element:", largest)
print("Smallest element:", smallest)

