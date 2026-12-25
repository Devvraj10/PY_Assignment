# Assignment 12 - Question 2
# Print all factors of the entered positive number.

number = int(input("Enter a number: "))

if number <= 0:
    print("Please enter a positive number.")
else:
    print("Factors:", end=" ")
    for i in range(1, number + 1):
        if number % i == 0:
            print(i, end=" ")
    print()

# Expected Output:
# Enter a number: 12
# Factors: 1 2 3 4 6 12
