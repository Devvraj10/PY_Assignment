# Q2: Why should excessive use of global variables be avoided?
#
# Excessive global variables should be avoided because:
# 1. Many functions can change the same variable unexpectedly.
# 2. They make debugging and testing harder.
# 3. They make code harder to understand and maintain.
#
# Prefer passing values as function arguments and returning results.

def calculate_total(price, quantity):
    total = price * quantity
    return total

print(calculate_total(100, 3))

# Output:
# 300
