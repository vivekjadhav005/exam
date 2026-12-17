#Write a Python program to find the transpose of a matrix using lists. Accept the elements of the matrix from the user.

# Find transpose of a matrix using lists

r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))

matrix = []

print("Enter matrix elements:")

for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    matrix.append(row)

transpose = []

for i in range(c):
    row = []
    for j in range(r):
        row.append(matrix[j][i])
    transpose.append(row)

print("Original Matrix:")
for row in matrix:
    print(row)

print("Transpose Matrix:")
for row in transpose:
    print(row)


    