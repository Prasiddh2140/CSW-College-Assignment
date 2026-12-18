import numpy as np
matrix = np.arange(1, 26).reshape(5, 5)
print("Original 5x5 Matrix:\n", matrix)
second_row = matrix[1, :]
fourth_col = matrix[:, 3]
print("\na. Second Row:", second_row)
print("   Fourth Column:", fourth_col)
submatrix = matrix[1:4, 1:4]
print("\nb. Submatrix (Rows 2-4, Columns 2-4):\n", submatrix)
even_numbers = matrix[matrix % 2 == 0]
print("\nc. Even Numbers:", even_numbers)
sorted_desc = np.sort(matrix.flatten())[::-1]
print("\nd. Elements sorted in descending order:\n", sorted_desc)
matrix[0, :] = matrix[0, :] + 100
matrix[-1, :] = matrix[-1, :] + 100
print("\ne. Modified Matrix (+100 to first and last rows):\n", matrix)
zeros = matrix[matrix == 0]
print("\nf. Zero elements after modification:")
if zeros.size == 0:
    print("   No zero elements found.")
else:
    print("   Zero elements:", zeros)