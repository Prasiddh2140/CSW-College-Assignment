import numpy as np

def generate_data(size=1000):
    # Generates 1000 random floating-point numbers from a standard normal distribution
    return np.random.randn(size)

def analyze_data(arr):
    # a. Calculate mean, median, and standard deviation
    mean_val = np.mean(arr)
    median_val = np.median(arr)
    std_val = np.std(arr)

    # b. Calculate minimum, maximum, and range (max - min)
    min_val = np.min(arr)
    max_val = np.max(arr)
    data_range = np.ptp(arr)  # Same as max_val - min_val

    # c. Count values within 1, 2, and 3 standard deviations from the mean
    within_1_std = np.sum(np.abs(arr - mean_val) <= std_val)
    within_2_std = np.sum(np.abs(arr - mean_val) <= 2 * std_val)
    within_3_std = np.sum(np.abs(arr - mean_val) <= 3 * std_val)

    # d. Store all calculated statistics and counts in a dictionary
    stats = {
        "Mean": round(float(mean_val), 4),
        "Median": round(float(median_val), 4),
        "Standard Deviation": round(float(std_val), 4),
        "Minimum": round(float(min_val), 4),
        "Maximum": round(float(max_val), 4),
        "Range": round(float(data_range), 4),
        "Within 1 Std Dev": int(within_1_std),
        "Within 2 Std Dev": int(within_2_std),
        "Within 3 Std Dev": int(within_3_std)
    }
    return stats

# e. Call the functions and display the dictionary outside the analysis function
data = generate_data(1000)
results = analyze_data(data)

print("--- Statistical Analysis Results ---")
for key, value in results.items():
    print(key, ":", value)