# Q1. Return the square of each number using map() and a lambda function.

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

squares = list(map(lambda number: number ** 2, numbers))

print("Squares:", squares)
