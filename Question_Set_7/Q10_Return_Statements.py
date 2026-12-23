# Q10: Difference between return x, return x, y, and return

def return_one():
    x = 10
    return x

def return_two():
    x = 10
    y = 20
    return x, y  # Python returns these values as a tuple.

def return_nothing():
    print("Function finished")
    return  # Returns None.

print(return_one())
print(return_two())
print(return_nothing())

# Output:
# 10
# (10, 20)
# Function finished
# None
