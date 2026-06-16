import numpy as np
arr = np.array([1, 2, 3, 4, 5])

view_arr = arr[1:4]

view_arr[0] = 100

copy_arr = arr.copy()

copy_arr[1] = 999

print("Original Array :", arr)

print("\nView Array :", view_arr)

print("\nDeep Copy Array :", copy_arr)