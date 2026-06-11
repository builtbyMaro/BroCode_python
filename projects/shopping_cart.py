# Shopping Cart Programme


item = input("What item would you like to buy?:")
price = float(input("What is the price?:"))
quantity = int(input("How many would you like ?:"))
total = price * quantity

proceed = input(f"{quantity} {item} would cost you ${round(total, 3)}, proceed ? Y/N:").lower()

while not proceed == "y" and not proceed == "n":
    print(f"{proceed} is not valid")
    proceed = input("Please enter Y/N: ").lower()
if proceed == "y":
   print(f"You've successfully purchased {quantity} {item} at ${round(total, 3)}")
elif proceed == "n":
   print("Your purchase has been cancelled.")
