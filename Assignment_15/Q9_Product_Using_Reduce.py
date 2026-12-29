# Q9. Return the product of all elements using reduce() and a lambda function.

from functools import reduce

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

product = reduce(lambda first, second: first * second, numbers)

print("Product:", product)
