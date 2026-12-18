import numpy as np
import matplotlib.pyplot as plt

# 1. Generate 50 equally spaced values between 0 and 2π
x = np.linspace(0, 2 * np.pi, 50)

# 2. Compute sine, cosine, and tangent of each value
sin_y = np.sin(x)
cos_y = np.cos(x)
tan_y = np.tan(x)

# 3. Plot the sine, cosine, and tangent curves using Matplotlib
plt.figure(figsize=(10, 6))

plt.plot(x, sin_y, label="sin(x)", color="blue", marker="o", markersize=3)
plt.plot(x, cos_y, label="cos(x)", color="green", marker="s", markersize=3)
plt.plot(x, tan_y, label="tan(x)", color="red", linestyle="--")

# Limit the y-axis so the vertical asymptotes of tan(x) don't squash sin(x) and cos(x)
plt.ylim(-3, 3)

# Add labels, title, grid, and legend
plt.title("Sine, Cosine, and Tangent Curves (0 to 2π)")
plt.xlabel("Angle (radians)")
plt.ylabel("Value")
plt.axhline(0, color="black", linewidth=0.8)  # x-axis line
plt.grid(True, linestyle=":", alpha=0.7)
plt.legend()

plt.show()