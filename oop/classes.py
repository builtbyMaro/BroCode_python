# # class = a blueprint used to design the structure and layout of an object

# class Car:
#     def __init__(self, model, year, color, for_sale):
#         self.model = model
#         self.year = year
#         self.color = color
#         self.for_sale = for_sale
    
# # Methods are actions that our object can perform

#     def drive(self):
#         print(f"You drove the {self.color} {self.model}")

#     def stop(self):
#         print(f"You stopped the {self.color} {self.model}")

#     def describe(self):
#         print(f"{self.year} {self.color} {self.model}")


# class Student:

#     # class variables
#     class_year = 2024
#     num_students = 0

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Student.num_students += 1

# student1 = Student("Maro", 20)
# student2 = Student("Rossy", 17)
# student3 = Student("Mega", 7)
# student4 = Student("Samuel", 5)


# # when accessing a class variable it is best practice to use the class itself and not an instance of it.
# print(f"My grauating class of {Student.class_year} has {Student.num_students} students")
# print(student1.name)
# print(student2.name)
# print(student3.name)
# print(student4.name)

# # Inheritance =  Allows a class to inherit attributes and methods from another class.
# # Helps with code reusability and extensibility

# class Animal:
#     def __init__(self, name):
#         self.name =name
#         self.is_alive = True

#     def eat(self):
#         print(f"{self.name} is eating")

#     def sleep(self):
#         print(f"{self.name} is sleeping")


# class Dog(Animal):
#     def speak(self):
#         print("WOOF!")

# class Cat(Animal):
#     def speak(self):
#         print("MEOW!")

# class Mouse(Animal):
#     def speak(self):
#         print("SQUEK!")

# dog = Dog("Scooby")
# cat = Cat("Garfield")
# mouse = Mouse("Mickey")

# print(dog.name)
# print(dog.is_alive)
# cat.eat()
# mouse.sleep()

# dog.speak()
# cat.speak()
# mouse.speak()

# multiple inheritance = inherit from more than one parent class "C(A, B)"
# miltilevel inheritance =  inherit from a parent which inherits from another parent "C(B) <- B(A) <- A"

# class Prey(Animal):
#     def flee(self):
#         print(f"{self.name} is fleeing")

# class Predator(Animal):
#     def hunt(self):
#         print(f"{self.name} is hunting")

# #multi level inheritance "Animal -> Predator(Animal) -> Hawk(Predator)"
# class Rabbit(Prey):
#     pass

# #multi level inheritance "Animal -> Predator(Animal) -> Hawk(Predator)"
# class Hawk(Predator):
#     pass

# # multiple & multilevel inheritance "Animal -> Predator/Prey(Animal) -> Fish(Predator, Prey)"
# class Fish(Prey, Predator):
#     pass

# rabbit = Rabbit("Bugs")
# hawk = Hawk("Tony")
# fish = Fish("Nemo")

# rabbit.flee()
# hawk.hunt()
# fish.hunt()
# fish.flee()
# rabbit.sleep()
# hawk.eat()


# super() = function used in a child to call mathods froma parent class(superclass).
# Allows you to extend the functionality of teh inherited methods.

class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}.")

class Circle(Shape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius = radius

    def describe(self):
        print(f"It is a circle with an area of {3.14 * self.radius**2}")
        super().describe()

class Square(Shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width

    def describe(self):
        print(f"It is a square with an area of {self.width**2}")
        super().describe()

class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height

    def describe(self):
        print(f"It is a triangle with an area of {self.width * self.height / 2}")
        super().describe()


circle = Circle(color="Blue", is_filled=True, radius=5)
square = Square(color="Red", is_filled=False, width=10)
triangle = Triangle(color="Green", is_filled=False, width=10, height=15 )

print(triangle.color)
print(triangle.is_filled)
print(triangle.width)

circle.describe()
square.describe()
triangle.describe()