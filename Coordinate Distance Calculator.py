# Coordinate Distance Calculator
# This program calculates the distance between two points
# in 2D or 3D coordinate systems.

import math


print("=" * 45)
print("       COORDINATE DISTANCE CALCULATOR")
print("=" * 45)

while True:

    print("\nChoose the coordinate system:")
    print("1. 2D (x, y)")
    print("2. 3D (x, y, z)")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":

        # Get coordinates for the first point
        x1 = float(input("\nEnter x1: "))
        y1 = float(input("Enter y1: "))

        # Get coordinates for the second point
        x2 = float(input("Enter x2: "))
        y2 = float(input("Enter y2: "))

        # Calculate differences
        dx = x2 - x1
        dy = y2 - y1

        # Calculate the distance using the Euclidean formula
        distance = math.sqrt(dx ** 2 + dy ** 2)

        print("\nDistance between the two points:", distance)

    elif choice == "2":

        # Get coordinates for the first point
        x1 = float(input("\nEnter x1: "))
        y1 = float(input("Enter y1: "))
        z1 = float(input("Enter z1: "))

        # Get coordinates for the second point
        x2 = float(input("Enter x2: "))
        y2 = float(input("Enter y2: "))
        z2 = float(input("Enter z2: "))

        # Calculate differences
        dx = x2 - x1
        dy = y2 - y1
        dz = z2 - z1

        # Calculate the distance using the 3D Euclidean formula
        distance = math.sqrt(dx ** 2 + dy ** 2 + dz ** 2)

        print("\nDistance between the two points:", distance)

    else:
        print("\nInvalid choice! Please select 1 or 2.")
        continue

    print("=" * 45)

    again = input("\nWould you like to calculate another distance? (yes/no): ")

    if again.lower() != "yes":
        print("\nThank you for using the Coordinate Distance Calculator!")
        break