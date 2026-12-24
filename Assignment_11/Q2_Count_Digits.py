# Q2: Accept one number and print the count of digits

num = abs(int(input("Enter a number: ")))

if num == 0:
    count = 1
else:
    count = 0
    while num > 0:
        num = num // 10
        count = count + 1

print("Count of digits:", count)
