# Membership operators are used to test whether a value or variable is found in a sequence. this includes strings, list, tuple, set and dictionaries
# in
# not in

word = "APPLE"

letter = input("Guess a letter in teh sseret word: ")

if letter in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not found")