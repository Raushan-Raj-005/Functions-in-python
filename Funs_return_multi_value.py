# Create a function that returns both the area and circumference of a circle given its radius.

import math

def circle_status(radius):
    area = math.pi * radius ** 2  # Calc Area
    circumference = 2 * radius * math.pi    # Calc Circumference
    return area, circumference

a, c = circle_status(2)

print("Area: ", a,  "Circumference: ", c)

print(f"Area: {a:.3f} Circumference: {c:.3f}")

print("Area:", round(a, 2), "Circumference:", round(c, 2))

print(f"Area: {a:.2f}")
print(f"Circumference: {c:.2f}")

print(f"Area: {a:.3f}\nCircumference: {c:.3f}")