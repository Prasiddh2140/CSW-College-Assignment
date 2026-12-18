import numpy as np
import matplotlib.pyplot as plt

# 1. Generate 100 equally spaced values between -20 and 25
x = np.linspace(-20, 25, 100)

# 2. Compute the two polynomial functions
y1 = x**3 - 15 * x**2 + 25
y2 = 2 * x**2 - 10 * x + 5

# 3. Plot both curves with different colors and line styles
plt.figure(figsize=(10, 6))

plt.plot(x, y1, color="blue", linestyle="-", linewidth=2, label="y1 = x³ - 15x² + 25")
plt.plot(x, y2, color="red", linestyle="--", linewidth=2, label="y2 = 2x² - 10x + 5")

# 4. Add title, X-axis label, and Y-axis label
plt.title("Plot of Two Polynomial Functions")
plt.xlabel("x")
plt.ylabel("y")

# Add axis lines and grid for better readability
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.grid(True, linestyle=":", alpha=0.7)

# 5. Display legend identifying both curves
plt.legend()

# 6. Show the graph
plt.show()