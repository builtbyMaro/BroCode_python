# [](Indexing operator) = This allows us access alements of a sequence.
# # [start : end : step]

# credit_num = "1234-5678-9012-3456"

# # Adding only one argument within the [] returns the character in that index
# start_num = credit_num[0]

# # Adding two arguments within the [] returns the character from the first argument to the character before the second argument
# start_end = credit_num[0:4]
# start_end2 = credit_num[5:9]

# # you can use one argument and a column also
# end_index = credit_num[:4] # Returns from first index to before the 4th index
# start_index = credit_num[5:] # Returns from the 5th index to the end of the string

# # you can also get the index from behind using a negative sign before the argument (the index from behind starts from 1)
# last_index = credit_num[-5]


# # You can access certain points within a string using steps [::] (It always includes the first character)
# second_step = credit_num[::2] # This returns every second character

# third_step = credit_num[::3] # This returns every third character

# print(second_step)

# Excercise: Return the last 4 digits of a set of number

# phone = "09123456789"

# last_digits = phone[-4:]

# print(f"xxxxxxx{last_digits}")

# Excercise 2: Reverse the characters in a string

# name = "princewill"

# reversed_name = name[::-1]
# print(reversed_name)