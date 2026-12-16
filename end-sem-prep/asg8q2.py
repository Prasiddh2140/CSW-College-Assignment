import numpy as np

# a. Array from 10 to 50 with a step size of 5 using arange()
arr_a = np.arange(10, 51, 5)
print("a. Array using arange(10, 51, 5):\n", arr_a)

# b. 10 equally spaced values between 0 and 100 using linspace()
arr_b = np.linspace(0, 100, 10)
print("\nb. 10 equally spaced values using linspace(0, 100, 10):\n", np.round(arr_b, 2))

# c. 4 x 4 identity matrix using eye()
arr_c = np.eye(4)
print("\nc. 4x4 Identity Matrix using eye(4):\n", arr_c)

# d. 3 x 4 arrays filled with zeros, ones, and constant value 7
zeros_arr = np.zeros((3, 4))
ones_arr = np.ones((3, 4))
sevens_arr = np.full((3, 4), 7)

print("\nd. 3x4 Array of Zeros:\n", zeros_arr)
print("\n   3x4 Array of Ones:\n", ones_arr)
print("\n   3x4 Array of Constant 7:\n", sevens_arr)

# e. 3 x 3 array using fromfunction() where element = row index + column index
arr_e = np.fromfunction(lambda i, j: i + j, (3, 3), dtype=int)
print("\ne. 3x3 Array using fromfunction() (row + col):\n", arr_e)