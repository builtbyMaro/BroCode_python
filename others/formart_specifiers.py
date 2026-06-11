# # Formart specifiers allows us to formart a vlue based on what flags are inserted.

# # .(number)f = round to that many decimal places (fixed point)
# # :(number) = allocate tht many spaces
# # :03 = allocate and zero pad that many spaces
# # :< = left justify
# # :> = right justify
# # :^ = center justify
# # :+ = use a plus sign to indicate positive values
# # := = place sign to leftmost position
# # :  = insert a space before positive numbers
# # :, = comma seperator
# # These specifiers can be matched together to reach a certain goal


# price1 = 3.14159
# price2 = -3.14159
# price3 = 3.14159
# price4 = 3.14159
# price5 = 3.14159
# price6 = 3.14159
# price7 = 3.14159
# price8 = 3.14159
# price9 = 3000.14159
# price10 = 3000.14159


# print(f"Price 1 is ${price1:.2f}")
# print(f"Price 2 is ${price2:010}")
# print(f"Price 3 is ${price3:<10}")
# print(f"Price 4 is ${price4:>10}")
# print(f"Price 5 is ${price5:^10}")
# print(f"Price 6 is ${price6:+}")
# print(f"Price 7 is ${price7:=+10}")
# print(f"Price 8 is ${price8: }")
# print(f"Price 9 is ${price9:,}")
# print(f"Price 10 is ${price10:+,.2f}")