import numpy as np

arr = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
])

h_split = np.hsplit(arr, 2)

v_split = np.vsplit(arr, 2)

print("Original Array:\n", arr)

print("\nHorizontal Split:")
for i in h_split:
    print(i)

print("\nVertical Split:")
for i in v_split:
    print(i)