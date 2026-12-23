# Question 6: Example of importing all names using *
# This example works, but explicit module imports are usually clearer.

from math import *
print("Using import *:", sqrt(49))

# Recommended style:
import math
print("Using import math:", math.sqrt(64))

# Expected Output:
# Using import *: 7.0
# Using import math: 8.0
