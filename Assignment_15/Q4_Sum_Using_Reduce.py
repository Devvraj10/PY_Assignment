# Q4. Return the sum of all elements using reduce() and a lambda function.

from functools import reduce

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

total = reduce(lambda first, second: first + second, numbers)

print("Sum:", total)
