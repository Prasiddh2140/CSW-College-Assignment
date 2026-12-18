import numpy as np

# Create a NumPy array from 1 to 25 and reshape it into a 5 x 5 matrix
matrix = np.arange(1, 26).reshape(5, 5)
print("Original 5x5 Matrix:\n", matrix)

# a. Extract the second row (index 1) and fourth column (index 3)
second_row = matrix[1, :]
fourth_col = matrix[:, 3]
print("\na. Second Row:", second_row)
print("   Fourth Column:", fourth_col)

# b. Extract the submatrix from rows 2 to 4 (indices 1 to 3) and columns 2 to 4 (indices 1 to 3)
submatrix = matrix[1:4, 1:4]
print("\nb. Submatrix (Rows 2-4, Columns 2-4):\n", submatrix)

# c. Extract all even numbers from the matrix
even_numbers = matrix[matrix % 2 == 0]
print("\nc. Even Numbers:", even_numbers)

# d. Sort the elements of the matrix in descending order
sorted_desc = np.sort(matrix.flatten())[::-1]
print("\nd. Elements sorted in descending order:\n", sorted_desc)

# e. Add 100 to the elements located in the first (index 0) and last (index -1) rows
matrix[0, :] = matrix[0, :] + 100
matrix[-1, :] = matrix[-1, :] + 100
print("\ne. Modified Matrix (+100 to first and last rows):\n", matrix)

# f. Identify and display all elements that are zero after the modification (if any)
zeros = matrix[matrix == 0]
print("\nf. Zero elements after modification:")
if zeros.size == 0:
    print("   No zero elements found.")
else:
    print("   Zero elements:", zeros)