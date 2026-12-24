# Q5: Accept one number and print all odd numbers up to that number

num = int(input("Enter a number: "))

for i in range(1, num + 1, 2):
    print(i, end=" ")
print()
