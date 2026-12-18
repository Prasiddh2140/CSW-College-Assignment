import numpy as np

# Create the NumPy array
arr = np.array([1, 2, 4, 8, 16])

# 1. Natural logarithm (base e)
ln_vals = np.log(arr)

# 2. Base-10 logarithm
log10_vals = np.log10(arr)

# 3. Base-2 logarithm
log2_vals = np.log2(arr)

# 4. Exponential (e^x) of each element
exp_vals = np.exp(arr)

# Display all results in a clean table (without f-strings)
print("Value\tln(x)\t\tlog10(x)\tlog2(x)\t\texp(x)")
print("-------------------------------------------------------------------------")

for i in range(len(arr)):
    print(arr[i], "\t", round(ln_vals[i], 4), "\t\t", round(log10_vals[i], 4),
          "\t\t", round(log2_vals[i], 4), "\t\t", round(exp_vals[i], 2))