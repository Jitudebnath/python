# Input dimensions of the matrices
r1 = int(input("Enter rows of first matrix: "))
c1 = int(input("Enter columns of first matrix: "))

r2 = int(input("Enter rows of second matrix: "))
c2 = int(input("Enter columns of second matrix: "))

# Check whether multiplication is possible
if c1 != r2:
    print("Matrix multiplication is not possible")
else:
    print("Enter first matrix:")
    A = [list(map(int, input().split())) for _ in range(r1)]

    print("Enter second matrix:")
    B = [list(map(int, input().split())) for _ in range(r2)]

    # Initialize result matrix with zeros
    result = [[0] * c2 for _ in range(r1)]

    # Matrix multiplication
    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                result[i][j] += A[i][k] * B[k][j]

    # Print result
    print("Resultant matrix:")
    for row in result:
        print(*row)