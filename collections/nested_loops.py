# nested loop = A loop within another loop (outer, inner)
# outer loop:
#   inner loop:

# for x in range(3):
#     for y in range(1, 10):
#         print(y, end = "")
#     print()

# Exercise: create a programme that let's a user create a rectangle. they can decide how many rown and columns it is.

# Video explanation
# row = int(input("Enter the amount of rows: "))
# column = int(input("Enter the amount of columns: "))
# symbol = input("Enter a symbol to use: ")

# for x in range(row):
#     for y in range(column):
#         print(symbol, end="")
#     print()



# My Upgraded version
row2 = int(input("Enter the amount of rows: "))
column2 = int(input("Enter the amount of columns: "))


for x in range(column2):
    print("-", end = "")

print()

for y in range(row2 - 2):
    for index, y in enumerate(range(column2)):
        if index == 0:
            print("|", end = "")
        elif index == column2 - 1:
            print("|")
        else:
            print(" ", end = "")

for x in range(column2):
    print("-", end = "")