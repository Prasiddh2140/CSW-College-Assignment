import numpy as np
import matplotlib.pyplot as plt

# Use arange() for a fixed step/interval of 0.1
x = np.arange(0, 2 * np.pi, 0.1)
sin_val = np.sin(x)
cos_val = np.cos(x)

plt.figure(figsize=(10, 6))

# Solid blue line for sine, dashed red line ("--") for cosine
plt.plot(x, sin_val, color="blue", linestyle="-", linewidth=2, label="Sin")
plt.plot(x, cos_val, color="red", linestyle="--", linewidth=2, label="Cos")

# Call title(), xlabel(), and ylabel() as functions with ()
plt.title("Sine and Cosine Functions")
plt.xlabel("X values (radians)")
plt.ylabel("Function values")

plt.grid(True, linestyle=":", alpha=0.7)
plt.legend()
plt.show()