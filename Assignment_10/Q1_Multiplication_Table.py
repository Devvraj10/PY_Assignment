# Q1: Accept one number and print its multiplication table up to 10

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num * i, end=" ")
print()
