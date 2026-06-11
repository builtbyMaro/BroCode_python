pi = 3.14159

def square(x):
    return x ** 2

def cube(x):
    return x ** 3

def circumference(radius):
    return 2 * pi * radius

def area(radius):
    return pi * radius ** 2

def greet(name):
    print(f"Hello {name.capitalize()}!")

def main():
    greet("maro")

if __name__ == '__main__':
    main()