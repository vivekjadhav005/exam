#Write a Python program to display all prime numbers between 1 and 100.

# Display prime numbers between 1 and 100

print("Prime numbers between 1 and 100 are:")

for num in range(2, 101):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        print(num, end=" ")

        