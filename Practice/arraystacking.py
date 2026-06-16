import numpy as np

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

vertical = np.vstack((A, B))

horizontal = np.hstack((A, B))

column_stack = np.column_stack((A, B))

print("Matrix A:\n", A)

print("\nMatrix B:\n", B)

print("\nVertical Stack:\n", vertical)

print("\nHorizontal Stack:\n", horizontal)

print("\nColumn-wise Stack:\n", column_stack)