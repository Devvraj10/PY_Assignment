# Q2. Return all even numbers using filter() and a lambda function.

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

print("Even numbers:", even_numbers)
