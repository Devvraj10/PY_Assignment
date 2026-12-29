# Q5. Return the maximum element using reduce() and a lambda function.

from functools import reduce

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

maximum = reduce(lambda first, second: first if first > second else second, numbers)

print("Maximum:", maximum)
