import numpy as np

# 1. Create an array of angles in degrees
degrees = np.array([0, 30, 45, 60, 90])

# 2. Convert the angles into radians using NumPy
radians = np.deg2rad(degrees)  # Alternatively: np.radians(degrees)

# 3. Compute sin, cos, and tan values of the angles
sin_vals = np.sin(radians)
cos_vals = np.cos(radians)
tan_vals = np.tan(radians)

# 4. Display the results in tabular format (without f-strings)
print("Degrees\tRadians\t\tSin\t\tCos\t\tTan")
print("-----------------------------------------------------------------")

for i in range(len(degrees)):
    # Handle tan(90°) cleanly since cos(90°) is a tiny floating-point number near 0
    if degrees[i] == 90:
        tan_display = "Undefined"
    else:
        tan_display = round(tan_vals[i], 4)

    print(degrees[i], "\t", round(radians[i], 4), "\t\t", round(sin_vals[i], 4),
          "\t\t", round(cos_vals[i], 4), "\t\t", tan_display)