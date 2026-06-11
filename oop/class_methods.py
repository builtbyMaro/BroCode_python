# Class methods = This allows operations related to teh class itself
# Takes (cls) as the first parameter, which represents the class itself.

# Instance method = Best for operations on istances of the class (objects)
# Statice methods = Best for utility functions that do not need access to class data
# Class methods = Best for class-level data or require access to the class itself


class Student:

    num_of_students = 0
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.num_of_students += 1
        Student.total_gpa += gpa

    # Instance method
    def get_info(self):
        return f"{self.name} {self.gpa}"
    
    @classmethod
    def get_num_of_students(cls):
        return f"Total number of students: {cls.num_of_students}"
    
    @classmethod
    def get_average_gpa(cls):
        if cls.num_of_students == 0:
            return 0
        else:
            return f"Average gpa: {cls.total_gpa / cls.num_of_students:.2f}"

student1 = Student("Maro", 3.42)
student2 = Student("Mega", 2.8)
student3 = Student("Samuel", 4.0)

print(Student.get_num_of_students())
print(Student.get_average_gpa())

