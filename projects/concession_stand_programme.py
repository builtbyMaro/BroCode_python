menu = {"Bread": 3.99,
        "Milk": 2.99,
        "Choco": 2.99,
        "Butter": 1.89,
        "Eggs": 0.99,
        "Corn flakes": 5.99,
        "Golden morn": 2.49,
        "Custard": 5.99} 

cart = []
total = 0

print("------ MENU ------")
for key, value in menu.items():
    print(f"{key:15}: ${value:.2f}")
print("----------------------")

while True:
    food = input("Select an item (q to quit): ").capitalize()
    if food == "Q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

print("----- Your Order -----")
for food in cart:
    total += menu.get(food)
    print(food, end = " ")

print()
print(f"Total is: ${total:.2f}")