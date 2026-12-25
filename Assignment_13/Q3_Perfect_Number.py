# Assignment 13 - Question 3
# Check whether a number is a perfect number.
# A perfect number is equal to the sum of its proper factors.

number = int(input("Enter a number: "))

if number <= 0:
    print("Please enter a positive number.")
else:
    total = 0

    for i in range(1, number):
        if number % i == 0:
            total += i

    if total == number:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

# Expected Output:
# Enter a number: 6
# Perfect Number
