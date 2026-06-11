# collection = A single variable used to store multiple values.
# List = [] ordered and changeable. Duplicates are OK
# Set = {} unordered and immutable, but Add/Remove OK. NO duplicates.
# Tuple = () ordered and unchangeable. Dublicates OK. FASTER

# # list
# fruits = ["apple", "orange", "banana", "coconut",]

# #Using indexing with lists
# print(fruits[3])

# loop through
#for fruit in fruits:
#    print(fruit)

# using the in opertator
#is_orange = "orange" in fruits # returns a boolean
#print(is_orange)

# changing the contents of a list using index
#fruits[0] = "pineapple"

#print(fruits)

# LIST METHODS

# appends() = let's you add values to the end of a list
#fruits.append("pineapple")

# remove() = let's you remove an element from a list
#fruits.remove("apple")

# insert() = let's you add a value at a given index
#fruits.insert(0, "apple")

# sort() = let's you sort a list in an ascending order and only works when all the values within the list are of the same data types.
#fruits.sort()

# reverse() = used to reverse a list
#fruits.reverse()

# clear() = removes everything in a list
#fruits.clear()

# index() = returns the index of a value
#print(fruits.index("apple"))

#count() = let's you count how many times a value appears in a list
#print(fruits.count("apple"))

#print(fruits)

# to get all the methods for lists:
#print(dir(fruits))
#print(help(fruits)) # with descriptions



# Set
students = {"princewill", "pascal", "alaba", "ayo"}

# loop through
#for student in students:
#    print(student)

# Set methods

# add() = let's you add values to the set
#students.add("maro")

# remove() = let's you remove values from the set
#students.remove("maro")

# pop() = let's you removes the first value in the set (note that this is random since sets are unordered)
#students.pop()

# clear() = pretty obvious
#students.clear()

#print(students)

# to get all set methods:
#print(dir(students))
#print(help(students)) # with descriptions



# Tuple
#laptops = ("dell", "hp", "lenovo", "macbook", "lenovo")

# loop through
#for laptop in laptops:
#    print(laptop)

# methods

# index() = finds the index of a given value
#print(laptops.index("hp"))

# count() = should be obvious by now
#print(laptops.count("lenovo"))

#print(laptops)