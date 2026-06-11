import time

# function() = A block of reusable code

# def happy_birthday(name, age):
#     print(f"Happy birthday to {name}!")
#     print(f"You are {age} years old!")
#     print("Happy birthday to you!")
#     print()

# happy_birthday("Bro", 20)
# happy_birthday("Steve", 30)
# happy_birthday("Joe", 40)


# Excercise

# def display_invoice(username, amount, due_date):
#     print(f"Hello {username}")
#     print(f"Your bill of ${amount:.2f} is due: {due_date}")

# display_invoice("Maro", 53.20, "18/12")


# Return statements = a statement used to end a function that sends a result bcak to the caller

# def add(x, y):
#     z = x + y
#     return z

# def substract(x, y):
#     z = x - y
#     return z

# z = substract(1,2)

# print(z)


# Excercise 2

# def create_name(first_name, last_name):
#     first = first_name.capitalize()
#     last = last_name.capitalize()
#     return first_name + " " + last_name

# full_name = create_name("Maro", "Ubido")

# print(full_name)


# Default arguments: This is a default value that a function can use if an argument is not added to the function

# def net_price(list_price, discount=0, tax=0.05):
#     return list_price * (1 - discount) * (1 + tax)

# print(net_price(500))

# Excercise 3

# def count(end, start = 0):
#     for x in range(start, end + 1):
#         print(x)
#         time.sleep(1)
#     print("DONE!")

# count(10)


# kEYWORD ARGUMENTS = an argument preceeded by an identifier
# helps with readability
# order of arguments dosen't matter

# def hello(greeting, title, first, last):
#     print(f"{greeting} {title}{first} {last}")

# hello("Hello", title="Mr.", last="Ubido", first="Maro")

# Exercise 4 

# def get_phone(country, area, first, last):
#     return f"{country}-{area}-{first}-{last}"

# phone_num = get_phone(country=234, area=915, first=765, last=7350)

# print(phone_num)


# Arbitriary arguments
# *args = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword arguments
# * unpacking operator = turns args to tuple and kwargs to dictionary


# def add(*args):
#     total = 0
#     for arg in args:
#         total += arg
#     return total

# print(add(1, 2, 3, 25))


# def print_address(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# print_address(street="23 Kajovo St.",apt="1", city="Udu", state="Delta", zip="00001",)


#Excercise 5


# def shipping_label(*args, **kwargs):
#     for arg in args:
#         print(arg, end=" ")
#     print()
#     for value in kwargs.values():
#         print(value, end= " ")

# shipping_label("Mr.", "Maro", "Ubido", street="23 Kajovo St.",apt="1", city="Udu", state="Delta", zip="00001",)