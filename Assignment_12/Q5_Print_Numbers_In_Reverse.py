# Assignment 12 - Question 5
# Print numbers from the entered number down to 1.

number = int(input("Enter a number: "))

if number <= 0:
    print("Please enter a positive number.")
else:
    for i in range(number, 0, -1):
        print(i, end=" ")
    print()

# Expected Output:
# Enter a number: 5
# 5 4 3 2 1
