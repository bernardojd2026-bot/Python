import math

radius = float(input("Please enter the radius of the cylinder: "))
height = float(input("Please enter the height of the cylinder: "))

area = 2 * math.pi * radius * (radius + height)
volume = math.pi * radius**2 * height

print("Surface area of the cylinder is", area, "square units.")
print("Volume of the cylinder is", volume, "cubic units.")