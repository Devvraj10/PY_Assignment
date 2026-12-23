# Q1: Difference between local and global variables

# Global variable: declared outside a function.
message = "I am global"

def show_variables():
    # Local variable: declared inside a function.
    name = "I am local"
    print(message)
    print(name)

show_variables()

# Output:
# I am global
# I am local
