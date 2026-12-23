# Question 1: Create and use a user-defined module
# Keep calculator.py and this file in the same folder.

import calculator

# Use functions defined in calculator.py
num1 = 20
num2 = 5

print("Addition:", calculator.add(num1, num2))
print("Subtraction:", calculator.subtract(num1, num2))
print("Multiplication:", calculator.multiply(num1, num2))

# Expected Output:
# Addition: 25
# Subtraction: 15
# Multiplication: 100
