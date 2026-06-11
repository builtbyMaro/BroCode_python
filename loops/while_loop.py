# while loop =  This executes some code WHILE something remains true
# Make sure to add an exit from the loop (A chance to change the value of the condition the loop executes on)

# name = input("Enter your name: ")

# while name == "":
#     print("You did not enter your name")
#     name = input("Enter your name: ")
# print(f"Welcome {name}")


# WHILE LOOP WITH LOGICAL OPERATORS

# food = input("Enter your favorite food (q to quit)")

# while not food == "q":
#     print(f"You like {food}")
#     food = input("Enter another of your favorite food (q to quit)")

# print("bye")

num = int(input("Enter a number between 1 - 10: "))

while num < 1 or num > 10:
    print(f"{num} is not valid")
    num = int(input("Enter a number between 1 - 10: "))

print(f"Your number is {num}")