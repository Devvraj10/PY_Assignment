# Q3. Return all odd numbers using filter() and a lambda function.

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

odd_numbers = list(filter(lambda number: number % 2 != 0, numbers))

print("Odd numbers:", odd_numbers)
