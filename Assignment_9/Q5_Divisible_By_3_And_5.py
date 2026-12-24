# Q5: Check whether a number is divisible by both 3 and 5

def CheckDivisibility(number):
    if number % 3 == 0 and number % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")


num = int(input("Enter a number: "))
CheckDivisibility(num)
