# Assignment 12 - Question 1
# Check whether the entered character is a vowel or consonant.

character = input("Enter a character: ")

if len(character) != 1 or not character.isalpha():
    print("Please enter a single alphabet.")
elif character.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonant")

# Expected Output:
# Enter a character: a
# Vowel
