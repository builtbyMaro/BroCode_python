import random

#print(help(random))

low = 1
high = 100
options = ("rock", "paper", "scissors")
cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

# randint() = returns a random integer within a given range
number = random.randint(low, high)

# random() = returns a random float between 0 and 1
float_number = random.random()

# choice() = returns a random values within a given collection
option = random.choice(options)

# shuffle() = randomly rearranges the values within a given collection
random.shuffle(cards)

print(option)