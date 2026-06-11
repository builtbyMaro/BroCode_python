import math

friends = 5

# Additon
#friends = friends + 1
#friends += 1 #(Augumented version)

# Substraction
#friends = friends - 2
#friends -= 2

# Multiplication
#friends = friends * 3
#friends *= 3

# Division
#friends = friends / 2
#friends /= 2

# Exponents (to the power)
#friends = friends ** 2
#friends **= 2

# Modulas (Returns the remainder of any division)
#remainder = friends % 2

# Floor division (This is a division method that returns an Integer. It removes any decimal portions)
#friends = friends // 2
#friends //= 2


#print(friends)
#print(remainder)

# BUILT IN MATH RELATED FUNCTIONS IN PYTHON

#w = -3
#x = math.pi
#y = 4
#z= 5

# round(): this function rounds a float to the nearest whole integer or can be used to reduce the number of values after a decimal point if given 2 arguments
#result = round(x)
#result = round(x, 3)

# abs(): this function finds the absolute value of a number(the distance away from zero as a whole number).
#result = abs(w)

# pow(): this function takes 2 arguments, base and exponent. It raises the base to the power of the exponent
#result = pow(3, 3)

# max(): this function helps you find the maximum value of various values
#result = max(x, y, z)

# min(): this function helps you find the minimum value of various values
#result = min(x, y, z)





# USING CONSTANTS AND FUNCTIONS FROM THE MATH CLASS(IMPORTED AT THE TOP OF THIS FILE)

#pi = math.pi

#x = 3.5
#y = 5
#z = 9

# sqrt(): this calculates the square root of the argument parsed.
#square_root = math.sqrt(z)

# ceil(): this rounds up a float to the next integer
#result = math.ceil(x)

# floor(): this rounds up a float to the previous integer
#result = math.floor(x)

#print(result)

# EXCECISE: CALCULATE THE CIRCUMFRENCE OF A CIRCLE (2 x pi x r)

#radius = float(input("Enter the radius of your circle: "))

#circumfrence = 2 * math.pi * radius

#print(f"The circumfrence of your circle is: {round(circumfrence, 2)}cm")

# EXCERCISE: CALCULATE THE AREA OF A CIRCLE (pi X R^2)

#radius = float(input("Enter the radius of your circle: "))

#area = math.pi * pow(radius, 2)

#print(f"The area of your circle is: {round(area, 2)}cm")

#EXCERCISE: FIND THE HYP0THENUS OF A RIGHT ANGLE TRIANGLE (c = squar root of a^2 + b^2)

#a = float(input("Enter side a of your triangle: "))
#b = float(input("Enter side b of your triangle: "))

#c = math.sqrt(pow(a, 2) + pow(b, 2))

#print(f"The c side of your triangle is: {round(c, 2)}cm")