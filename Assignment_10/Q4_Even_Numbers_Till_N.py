# Q4: Accept one number and print all even numbers up to that number

num = int(input("Enter a number: "))

for i in range(2, num + 1, 2):
    print(i, end=" ")
print()
