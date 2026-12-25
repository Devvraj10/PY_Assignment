# Assignment 13 - Question 5
# Display the grade according to the entered marks.

marks = float(input("Enter marks: "))

if marks < 0 or marks > 100:
    print("Please enter marks between 0 and 100.")
elif marks >= 75:
    print("Distinction")
elif marks >= 60:
    print("First Class")
elif marks >= 50:
    print("Second Class")
else:
    print("Fail")

# Grade Conditions:
# 75 and above - Distinction
# 60 to below 75 - First Class
# 50 to below 60 - Second Class
# Below 50 - Fail

# Expected Output:
# Enter marks: 80
# Distinction
