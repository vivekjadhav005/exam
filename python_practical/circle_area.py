#Write a Python program to calculate the area of 10 circles from a list of radii using lambda and map() function.

import math

radii = []

print("Enter the radii of 10 circles:")

for i in range(10):
    r = float(input("Enter radius: "))
    radii.append(r)

area = list(map(lambda r: math.pi * r * r, radii))

print("\nAreas of 10 circles:")
for a in area:
    print(round(a, 2))

    