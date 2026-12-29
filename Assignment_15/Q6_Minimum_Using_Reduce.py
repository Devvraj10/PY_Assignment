# Q6. Return the minimum element using reduce() and a lambda function.

from functools import reduce

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

minimum = reduce(lambda first, second: first if first < second else second, numbers)

print("Minimum:", minimum)
