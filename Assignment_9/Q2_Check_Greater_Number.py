# Q2: Accept two numbers and print the greater number

def ChkGreater(num1, num2):
    if num1 > num2:
        print(num1, "is greater")
    elif num2 > num1:
        print(num2, "is greater")
    else:
        print("Both numbers are equal")


first = int(input("Enter first number: "))
second = int(input("Enter second number: "))

ChkGreater(first, second)
