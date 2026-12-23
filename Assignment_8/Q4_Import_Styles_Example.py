# Question 4: Different ways to import a module
import math
from math import sqrt
import math as m

print("Complete module:", math.sqrt(25))
print("Specific function:", sqrt(36))
print("Module alias:", m.sqrt(49))

# Expected Output:
# Complete module: 5.0
# Specific function: 6.0
# Module alias: 7.0
