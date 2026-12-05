# Name: John Louie C. Caasi
# Section: IV-BSIT-A
# Activity: P8 - Inheritance and Polymorphism
# Date: November 22, 2026


# Parent class
class Person:

    # Constructor for initializing common attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method for introducing a person
    def introduce(self):
        print(f"Hello! My name is {self.name}. I am {self.age} years old.")


# Child class that inherits from Person
class Student(Person):

    # Constructor for initializing student attributes
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Overriding the introduce() method
    def introduce(self):
        print("\n===== STUDENT INTRODUCTION =====")
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")
        print(f"My Student ID is {self.student_id}.")
        print(f"I am taking {self.course}.")


# Child class that inherits from Person
class Teacher(Person):

    # Constructor for initializing teacher attributes
    def __init__(self, name, age, subject, years_experience):
        super().__init__(name, age)
        self.subject = subject
        self.years_experience = years_experience

    # Overriding the introduce() method
    def introduce(self):
        print("\n===== TEACHER INTRODUCTION =====")
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")
        print(f"I teach {self.subject}.")
        print(f"I have {self.years_experience} years of teaching experience.")


# Main program

print("===== INHERITANCE AND POLYMORPHISM =====")

# Create Student objects
student1 = Student("John Caasi", 20, "2026-001", "BS Information Technology")
student2 = Student("Maria Santos", 21, "2026-002", "BS Information Technology")

# Create Teacher objects
teacher1 = Teacher("Mr. Reyes", 35, "Computer Programming", 10)
teacher2 = Teacher("Ms. Garcia", 32, "Networking", 7)


# Place different objects in one list
people = [student1, student2, teacher1, teacher2]


# Demonstrate polymorphism
print("\n===== PEOPLE INFORMATION =====")

for person in people:
    person.introduce()


# Demonstrate inheritance
print("\n===== INHERITANCE DEMONSTRATION =====")
print("Student inherits common attributes from Person.")
print("Teacher also inherits common attributes from Person.")
print("Both child classes use super().__init__() to initialize name and age.")


# Explanation:
# This program demonstrates inheritance because Student and Teacher
# inherit the common attributes name and age from the Person parent class.
# Both child classes use super().__init__() to initialize these attributes.
# Polymorphism is demonstrated when different objects are placed in one list
# and the same introduce() method produces different outputs for each object.
