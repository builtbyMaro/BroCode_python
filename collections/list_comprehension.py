# List comprehension is a concise way to create lists
# They're compact and easier to read than traditional loops.
# [(expression) for (value) in (iterable) if (condition)]

# traditional expression
# doubles = []
# for x in range(1,11):
#     doubles.append(x * 2)

# print(doubles)

# doubles = [x * 2 for x in range(1, 11)]
# triples = [y * 3 for y in range(1, 11)]
# squares = [z * z for z in range(1, 11)]

# print(squares)

# fruits = ["apples", "orange", "banana", "coconut"]
# uppercase_fruits = [fruit.upper() for fruit in fruits]
# fruit_chars = [fruit[0] for fruit in fruits]

# print(fruit_chars)

# with conditions

# numbers = [1, -2, 3, -4, 5, -6, 7, -8]

# positive_nums = [num for num in numbers if num >= 0]
# negative_nums = [num for num in numbers if num < 0]
# even_nums = [num for num in numbers if not num % 2 ]
# odd_nums = [num for num in numbers if num % 2 ]

# print(odd_nums)

# Excercise

# grades = [85, 42, 79, 90, 56, 61, 30]

# passing_grades = [grade for grade in grades if grade >= 60]

# print(passing_grades)