# Q3: The global keyword
# Use global inside a function when you need to reassign a module-level variable.

count = 10

def update_count():
    global count
    count = 20

update_count()
print(count)

# Output:
# 20
