import matplotlib.pyplot as plt
import numpy as np

# Function to get coordinates of an equilateral triangle
def triangle(radius=1, rotation=0):
    angles = np.linspace(0, 2*np.pi, 4)[:3] + rotation
    x = radius * np.cos(angles)
    y = radius * np.sin(angles)
    return x, y

plt.figure(figsize=(6,6))

# First triangle (pointing up)
x1, y1 = triangle(radius=1, rotation=np.pi/2)
plt.plot(x1.tolist() + [x1[0]], y1.tolist() + [y1[0]], color="black")

# Second triangle (pointing down)
x2, y2 = triangle(radius=1, rotation=-np.pi/2)
plt.plot(x2.tolist() + [x2[0]], y2.tolist() + [y2[0]], color="black")

# Formatting
plt.gca().set_aspect('equal')
plt.axis("off")
plt.show()
