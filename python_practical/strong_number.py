#Write a Python program to check whether a given number is a Strong number.

# Check whether a number is Strong Number or not

num = int(input("Enter a number: "))

temp = num
sum = 0

while num > 0:
    digit = num % 10

    fact = 1
    for i in range(1, digit + 1):
        fact = fact * i

    sum = sum + fact
    num = num // 10

if sum == temp:
    print("The number is a Strong Number")
else:
    print("The number is not a Strong Number")

    