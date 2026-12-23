# Q9: Why use if __name__ == "__main__"?
# It makes the code below run only when this file is executed directly.
# It prevents that code from running automatically when this file is imported.

def main():
    print("Main program is running.")

if __name__ == "__main__":
    main()

# Output when run directly:
# Main program is running.
