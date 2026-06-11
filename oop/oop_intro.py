# object = A "bundle" of related attributes (variables) and methods (functions)

from classes import Car

car1 = Car("Mercedes G63", 2024, "Black", False)
car2 = Car("Lexus ES350 S", 2023, "Red", True)
car3 = Car("BMW M4 Comp", 2021, "Black", True)

car3.drive()
car2.stop()
car1.describe()