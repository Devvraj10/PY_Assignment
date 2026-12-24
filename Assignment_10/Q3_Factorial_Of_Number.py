# Q3: Accept one number and print its factorial

num = int(input("Enter a number: "))
factorial = 1

for i in range(1, num + 1):
    factorial = factorial * i

print("Factorial:", factorial)
