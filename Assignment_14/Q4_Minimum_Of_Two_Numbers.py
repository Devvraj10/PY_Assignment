# Q4. Return the minimum of two numbers using a lambda function.

minimum = lambda a, b: a if a < b else b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Minimum:", minimum(num1, num2))
