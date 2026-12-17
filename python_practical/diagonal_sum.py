#Write a Python program to find the sum of the diagonal elements of a square matrix. Accept the elements of the matrix from the user.

# Sum of diagonal elements of a square matrix

n = int(input("Enter size of matrix: "))

matrix = []

print("Enter matrix elements:")

for i in range(n):
    row = []
    for j in range(n):
        row.append(int(input()))
    matrix.append(row)

sum = 0

for i in range(n):
    sum += matrix[i][i]

print("Matrix:")
for row in matrix:
    print(row)

print("Sum of diagonal elements:", sum)


