# Q7. Return strings having a length greater than 5 using filter() and a lambda function.

words = input("Enter words separated by spaces: ").split()

long_words = list(filter(lambda word: len(word) > 5, words))

print("Strings with length greater than 5:", long_words)
