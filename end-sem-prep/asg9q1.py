import numpy as np

# Create a NumPy array of 10 equally spaced values between 0 and π
arr = np.linspace(0, np.pi, 10)

# 1. Compute sine values
sine_vals = np.sin(arr)

# 2. Compute cosine values
cosine_vals = np.cos(arr)

# 3. Compute square root of each element
sqrt_vals = np.sqrt(arr)

# 4. Display all results with proper formatting
print("Index\tValue (rad)\tSine\t\tCosine\t\tSquare Root")
print("-------------------------------------------------------------------")

for i in range(len(arr)):
    print(i + 1, "\t", round(arr[i], 4), "\t\t", round(sine_vals[i], 4),
          "\t\t", round(cosine_vals[i], 4), "\t\t", round(sqrt_vals[i], 4))