# Assignment 12 - Question 4
# Print numbers from 1 up to the entered number.

number = int(input("Enter a number: "))

if number <= 0:
    print("Please enter a positive number.")
else:
    for i in range(1, number + 1):
        print(i, end=" ")
    print()

# Expected Output:
# Enter a number: 5
# 1 2 3 4 5
