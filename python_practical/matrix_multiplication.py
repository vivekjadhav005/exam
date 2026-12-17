#Write a Python program to multiply two matrices using lists. Accept the elements of the matrices from the user.

# Multiply two matrices using lists

r1 = int(input("Enter rows of first matrix: "))
c1 = int(input("Enter columns of first matrix: "))

r2 = int(input("Enter rows of second matrix: "))
c2 = int(input("Enter columns of second matrix: "))

if c1 != r2:
    print("Matrix multiplication is not possible")
else:
    print("Enter elements of first matrix:")
    A = []
    for i in range(r1):
        row = []
        for j in range(c1):
            row.append(int(input()))
        A.append(row)

    print("Enter elements of second matrix:")
    B = []
    for i in range(r2):
        row = []
        for j in range(c2):
            row.append(int(input()))
        B.append(row)

    C = []
    for i in range(r1):
        row = []
        for j in range(c2):
            sum = 0
            for k in range(c1):
                sum += A[i][k] * B[k][j]
            row.append(sum)
        C.append(row)

    print("Resultant Matrix:")
    for row in C:
        print(row)

        