# Assignment 13 - Question 4
# Print the binary equivalent of a number.

number = int(input("Enter a number: "))

if number < 0:
    print("Please enter a non-negative number.")
else:
    binary = bin(number)[2:]
    print("Binary equivalent:", binary)

# Expected Output:
# Enter a number: 10
# Binary equivalent: 1010
