# Name: John Louie C. Caasi
# Section: IV-BSIT-A
# Activity: P7 - Student Management System with Classes
# Date: November 22, 2026


# Class for storing student information
class Student:

    # Constructor for initializing student attributes
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course

        # Private attribute
        self.__grade = 0.0

        # Set the initial grade using the validation method
        if not self.set_grade(grade):
            raise ValueError("Invalid grade! Grade must be between 0 and 100.")

    # Method for displaying student information
    def display_info(self):
        print("\nStudent ID:", self.student_id)
        print("Full Name:", self.name)
        print("Course/Section:", self.course)
        print("General Average:", f"{self.__grade:.2f}")

    # Method for updating student information
    def update_information(self, new_name, new_course):
        if new_name.strip() != "":
            self.name = new_name

        if new_course.strip() != "":
            self.course = new_course

        print("Student information successfully updated!")

    # Method for reading the private grade
    def get_grade(self):
        return self.__grade

    # Method for changing the private grade
    def set_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        else:
            print("Invalid grade! Please enter a grade from 0 to 100.")
            return False


# Class for storing subject information
class Subject:

    # Constructor for initializing subject attributes
    def __init__(self, subject_code, subject_name, units):
        self.subject_code = subject_code
        self.subject_name = subject_name
        self.units = units

    # Method for displaying subject information
    def display_subject(self):
        print("\n===== SUBJECT INFORMATION =====")
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)
        print("Units:", self.units)


# Class for managing a section and its students
class Section:

    # Constructor for initializing section information
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    # Method for adding students to the section
    def add_student(self, student):
        self.students.append(student)

    # Method for displaying all students in the section
    def display_students(self):
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("Section:", self.section_name)
        print("Subject:", self.subject.subject_name)

        if len(self.students) == 0:
            print("No students found in this section.")
            return

        for number, student in enumerate(self.students, start=1):
            print(f"\n----- STUDENT {number} -----")
            student.display_info()

        print("\nTotal Students:", len(self.students))


# Main program

# Create a Subject object
subject1 = Subject("IT101", "Introduction to Computer Programming", 3)

# Display subject information
subject1.display_subject()

# Create a Section object
section1 = Section("IV-BSIT-A", subject1)


# Create three Student objects
student1 = Student("2026-001", "Juan Cruz", "IV-BSIT-A", 90.50)
student2 = Student("2026-002", "Maria Santos", "IV-BSIT-A", 92.00)
student3 = Student("2026-003", "Pedro Reyes", "IV-BSIT-A", 85.75)


# Add the students to the section
section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)


# Display the original student records
print("\n===== ORIGINAL STUDENT RECORDS =====")
section1.display_students()


# Update the information of one student
print("\n===== UPDATING STUDENT INFORMATION =====")

student2.update_information("Maria Santos", "IV-BSIT-A")
student2.set_grade(95.00)


# Demonstrate grade validation
print("\n===== TESTING GRADE VALIDATION =====")
print("Attempting to change Pedro's grade to 105...")

student3.set_grade(105)


# Display the updated student records
print("\n===== UPDATED STUDENT RECORDS =====")
section1.display_students()


# Demonstrate reading a private attribute through a method
print("\n===== PRIVATE ATTRIBUTE ACCESS =====")
print("Maria's updated grade:", student2.get_grade())
