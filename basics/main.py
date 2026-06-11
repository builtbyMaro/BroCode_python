# This is my first python programme
# print("Hi Maro")
# print("Maro's a good guy")

# Variables

#Strings (A string is a series of text either within single or double quotes)

# first_name = "Maro"
# food = "Eguisi soup"
# email = "maro123@maro.com"

# Using f-string (An f-string is a way to use a variable with text like dynamic rendering)
# Simply put an 'f' before the quotes and then add your variable within {}

# print(f"Hello {first_name}")
# print(f"I like {food}")
# print(f"Your email is {email}")

#Integers (An Integer is a whole number)
# Do not put integers withing quotes, that would technically make them strings and you'll not be able to do arithmetic expressions.

# age = 21
# quantity = 6
# num_of_students = 24

# print(f"you are {age} years old.")
# print(f"You are buying {quantity} cars.")
# print(f"Your class has {num_of_students} students.")

#Floats (A float is a number that contains a decimal portion)

# price = 10.99
# gpa = 3.43
# distance = 5.3

# print(f"The price is ${price}")
# print(f"Your GPA is {gpa}")
# print(f"You ran a total of {distance} miles.")

#Booleans (A boolean is a value that is either true or false)

# is_boy = True
# for_sale = True
# is_online = False

# print(f"Are you a Boy ? : {is_boy}")

#Condition
# if for_sale:
#    print("Yes it is for sale") 
# else: 
#    print("No, it is not for sale.")

# if is_online:
#    print("You're online")
# else:
#    print("You're offline")

# Typecasting (The process of converting a variable from one data type to another.)
# str(), int(), float() and bool()

# name = "Maro Ubido"
# age = 19
# gpa = 3.43
# is_student = True
# year = 200

#print the data type
# print(type(name))

# conver gpa to integer
#gpa = int(gpa)
#print(gpa)

# convert age to float
# age = float(age)
# print(age)

# convert year to sring
# year = str(year)
# print(year)

# convert name to boolean
# name = bool(name)
# print(name)

# input() (A function that prompts the user to enter data)
# Returns the entered data as a string

# name = input("What is your name?:")
# age = input("How old are you ?:")

# converting the user input so we can execute arithmethic expressions with it
# age = int(age)
# age = age + 1

# print(f"Hello {name}!")
# print("HAPPY BIRTHDAY!")
# print(f"You're {age} years old")

# Pratice task calculate the area of a Rectangle (A = wl)

#length = float(input("Enter the length"))
#width = float(input("Enter the width"))

#area = length * width
#print(f"The area is: {area}cm")


# Practice task 2 Madlibs game
# word game where you create a story by fiiling in blanks with random words

# adjective1 = input("Enter an adjective (description): ")
# noun1 = input("Enter a noun (person, place, thing): ")
# adjective2 = input("Enter an adjective (description): ")
# verb1 = input("Enter a verb ending with 'ing': ")
# adjective3 = input("Enter an adjective (description): ")


# print(f"Today I went to a {adjective1} zoo.")
# print(f"In an exhibit, I saw a {noun1}")
# print(f"{noun1} was {adjective2} and {verb1}")
# print(f"I was {adjective3}!")

