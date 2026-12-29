# Q8. Return numbers divisible by both 3 and 5 using filter() and a lambda function.

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

divisible_numbers = list(filter(lambda number: number % 3 == 0 and number % 5 == 0, numbers))

print("Numbers divisible by both 3 and 5:", divisible_numbers)
