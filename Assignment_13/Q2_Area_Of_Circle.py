# Assignment 13 - Question 2
# Calculate the area of a circle.

radius = float(input("Enter the radius: "))

if radius < 0:
    print("Radius cannot be negative.")
else:
    area = 3.14159 * radius * radius
    print("Area of circle:", area)

# Expected Output:
# Enter the radius: 7
# Area of circle: 153.93791
