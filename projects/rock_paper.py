import random

options = ("rock", "paper", "scissors")
is_running = True

while is_running:
    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("Enter a choice (rock, paper, scissors): ")

    if player == computer:
        print("It's a Tie!")
    elif player == "rock" and computer == "scissors":
        print("You Win!")
    elif player == "paper" and computer == "rock":
        print("You Win!")
    elif player == "scissors" and computer == "paper":
        print("You Win!")
    else:
        print("You Lost!")

    if not input("Play again ? (Y/N): ").lower() == "y":
        is_running = False

print("Thanks for playing!")