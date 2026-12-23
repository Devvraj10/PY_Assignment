# Q5: Meaning of __main__
# "__main__" identifies the top-level environment of a program.
# A file run directly has __name__ set to "__main__".

def greet():
    print("This file is running as the main program.")

if __name__ == "__main__":
    greet()

# Output when run directly:
# This file is running as the main program.
