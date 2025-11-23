def mul(A, B):
    # Get the dimensions of the matrices
    rows_A = len(A)
    cols_A = len(A[0])
    rows_B = len(B)
    cols_B = len(B[0])

    # Check if matrix multiplication is possible
    if cols_A != rows_B:
        a = []
        return a

    # Initialize the result matrix with zeros
    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    # Perform matrix multiplication
    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]

    return result


A = [[1, 0, 0], [0, 0, 3], [0, 2, 0]]
B = [[1, 1], [0, .5], [2, 1 / 3.0]]
C = [[1, 0, 0], [0, 0, 0.5], [0, 1 / 3.0, 0]]
print(mul(A, B))
print(mul(B, A))
print(mul(A, C))
