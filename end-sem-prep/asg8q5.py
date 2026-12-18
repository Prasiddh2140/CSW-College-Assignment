import numpy as np

# Generate a NumPy array of 30 random integers between 1 and 100 (inclusive)
arr = np.random.randint(1, 101, size=30)
print("Original Array:\n", arr)

# a. Extract all numbers greater than 50
gt_50 = arr[arr > 50]
print("\na. Numbers greater than 50:\n", gt_50)

# b. Extract all numbers divisible by 3
div_3 = arr[arr % 3 == 0]
print("\nb. Numbers divisible by 3:\n", div_3)

# c. Extract numbers greater than 25 and less than 75
between_25_75 = arr[(arr > 25) & (arr < 75)]
print("\nc. Numbers greater than 25 and less than 75:\n", between_25_75)

# d. Replace all numbers less than 20 with zero (using a copy so original stays intact for part e)
modified_arr = arr.copy()
lt_20_count = np.sum(modified_arr < 20)
modified_arr[modified_arr < 20] = 0
print("\nd. Modified Array (numbers < 20 replaced with 0):\n", modified_arr)

# e. Identify numbers that are either divisible by 5 or greater than 80
div5_or_gt80 = arr[(arr % 5 == 0) | (arr > 80)]
print("\ne. Numbers divisible by 5 or greater than 80:\n", div5_or_gt80)

# f. Count the number of elements satisfying each condition
print("\nf. Counts for each condition:")
print("   Count (> 50):", gt_50.size)
print("   Count (divisible by 3):", div_3.size)
print("   Count (> 25 and < 75):", between_25_75.size)
print("   Count (< 20 replaced with 0):", lt_20_count)
print("   Count (divisible by 5 or > 80):", div5_or_gt80.size)