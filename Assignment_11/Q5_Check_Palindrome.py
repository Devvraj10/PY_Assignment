# Q5: Accept one number and check whether it is palindrome or not

num = int(input("Enter a number: "))
original = num
temp = abs(num)
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if num >= 0 and original == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")
