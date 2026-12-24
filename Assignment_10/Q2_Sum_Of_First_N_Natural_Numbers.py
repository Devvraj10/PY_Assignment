# Q2: Accept one number and print the sum of first N natural numbers

num = int(input("Enter a number: "))
total = 0

for i in range(1, num + 1):
    total = total + i

print("Sum:", total)
