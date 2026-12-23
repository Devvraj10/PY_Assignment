# Q6: Can a function return another function? Yes.

def outer():
    def inner():
        print("Hello from the inner function")

    return inner

returned_function = outer()
returned_function()

# Output:
# Hello from the inner function
