import numpy as np

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

elementwise = A * B

matrix_mul = A @ B

transpose_A = A.T

print("Matrix A:\n", A)

print("\nMatrix B:\n", B)

print("\nElement-wise Multiplication:\n", elementwise)

print("\nMatrix Multiplication:\n", matrix_mul)

print("\nTranspose of A:\n", transpose_A)