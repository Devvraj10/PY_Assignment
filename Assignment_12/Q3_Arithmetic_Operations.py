# Assignment 12 - Question 3
# Perform addition, subtraction, multiplication and division.

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)

if num2 == 0:
    print("Division: Cannot divide by zero.")
else:
    print("Division:", num1 / num2)

# Expected Output:
# Enter first number: 10
# Enter second number: 2
# Addition: 12.0
# Subtraction: 8.0
# Multiplication: 20.0
# Division: 5.0
