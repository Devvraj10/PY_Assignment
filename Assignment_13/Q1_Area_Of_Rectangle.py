# Assignment 13 - Question 1
# Calculate the area of a rectangle.

length = float(input("Enter the length: "))
width = float(input("Enter the width: "))

if length < 0 or width < 0:
    print("Length and width cannot be negative.")
else:
    area = length * width
    print("Area of rectangle:", area)

# Expected Output:
# Enter the length: 10
# Enter the width: 5
# Area of rectangle: 50.0
