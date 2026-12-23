# Q8: Behaviour of __name__
#
# When this file is executed directly:
#     __name__ is "__main__"
#
# When this file is imported:
#     __name__ is the module name, "Q8_Name_Behaviour"
#
# Try importing this file from another Python file to compare.

print("The value of __name__ is:", __name__)

# Direct execution output:
# The value of __name__ is: __main__
#
# Imported as Q8_Name_Behaviour output:
# The value of __name__ is: Q8_Name_Behaviour
