import numpy as np

# Create a NumPy array of 20 random integers between 10 and 100
arr = np.random.randint(10, 101, 20)

# a. Display the array, its shape, size, and data type
print("a. Original Array:", arr)
print("   Shape:", arr.shape)
print("   Size:", arr.size)
print("   Data Type:", arr.dtype)

# b. Reshape the array into a 4x5 matrix
matrix = arr.reshape(4, 5)
print("\nb. 4x5 Matrix:\n", matrix)

# c. Calculate and display sum, mean, median, and standard deviation
print("\nc. Statistics:")
print("   Sum:", np.sum(arr))
print("   Mean:", round(np.mean(arr), 2))
print("   Median:", np.median(arr))
print("   Standard Deviation:", round(np.std(arr), 2))

# d. Sort the original array in ascending and descending order
asc = np.sort(arr)
desc = asc[::-1]
print("\nd. Ascending Order:", asc)
print("   Descending Order:", desc)

# e. Create a copy, add 10 to each element, and verify original is unchanged
arr_copy = arr.copy()
arr_copy = arr_copy + 10
print("\ne. Modified Copy (+10):", arr_copy)
print("   Original Array (Unchanged):", arr)