import random

lowest_num = 1
highest_num = 300
answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True

print("Welcome to GUESS A NUMBER!")
guess = input(f"Select a number between {lowest_num} and {highest_num}: ")

while is_running:

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            guess = input(f"Please select a number between {lowest_num} and {highest_num}: ")
        elif guess < answer:
            guess = input("Too low! Try again!: ")
        elif guess > answer:
            guess = input("Too High! Try again!: ")
        else:
            print(f"CORRECT! The answer was {answer}")
            print(f"Number of guesses: {guesses}")
            is_running = False

    else:
        guess = input(f"Please select a number between {lowest_num} and {highest_num}: ")