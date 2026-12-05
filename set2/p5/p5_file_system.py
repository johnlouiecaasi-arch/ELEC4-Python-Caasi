# Name: John Louie C. Caasi
# Section: IV-BSIT-As
# Activity: P5 - Student Information File System
# Date: November 22, 2026


# Function for loading student records from the text file
def load_students():
    students = []

    try:
        with open("students.txt", "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    try:
                        student = {
                            "id": data[0].strip(),
                            "name": data[1].strip(),
                            "course": data[2].strip(),
                            "average": float(data[3].strip())
                        }

                        students.append(student)

                    except ValueError:
                        print("Warning: A record with an invalid average was skipped.")

    except FileNotFoundError:
        print("No existing student file found. Creating a new file.")

        # Create an empty students.txt file
        with open("students.txt", "w", encoding="utf-8") as file:
            pass

    return students


# Function for saving all student records to the text file
def save_students(students):
    with open("students.txt", "w", encoding="utf-8") as file:
        for student in students:
            file.write(
                f"{student['id']} | {student['name']} | "
                f"{student['course']} | {student['average']:.2f}\n"
            )


# Function for adding a new student
def add_student(students):
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if student_id == "":
        print("Student ID cannot be empty!")
        return

    # Check if the student ID already exists
    for student in students:
        if student["id"].casefold() == student_id.casefold():
            print("Student ID already exists!")
            return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    if name == "" or course == "":
        print("Name and Course/Section cannot be empty!")
        return

    # Validate the general average
    while True:
        try:
            average = float(input("Enter General Average: "))

            if 0 <= average <= 100:
                break
            else:
                print("Invalid average! Enter a value from 0 to 100.")

        except ValueError:
            print("Invalid input! Please enter a numeric average.")

    # Create a new student record
    new_student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }

    students.append(new_student)

    # Append the new record to the text file
    with open("students.txt", "a", encoding="utf-8") as file:
        file.write(
            f"{student_id} | {name} | {course} | {average:.2f}\n"
        )

    print("\nStudent record successfully added!")


# Function for displaying all student records
def display_students(students):
    print("\n===== ALL STUDENT RECORDS =====")

    if len(students) == 0:
        print("No student records found!")
        return

    for number, student in enumerate(students, start=1):
        print(f"\nStudent {number}")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", f"{student['average']:.2f}")

    print("\nTotal Students:", len(students))


# Function for searching a student using Student ID
def search_student(students):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["id"].casefold() == student_id.casefold():
            print("\nStudent record found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", f"{student['average']:.2f}")
            return

    print("Student record not found!")


# Function for updating student information
def update_student(students):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"].casefold() == student_id.casefold():

            print("\nStudent record found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", f"{student['average']:.2f}")

            print("\nEnter the new information.")
            print("Press Enter to keep the current information.")

            new_id = input(
                f"New Student ID [{student['id']}]: "
            ).strip()

            new_name = input(
                f"New Full Name [{student['name']}]: "
            ).strip()

            new_course = input(
                f"New Course/Section [{student['course']}]: "
            ).strip()

            # Check whether the new ID is already used
            if new_id != "":
                for other_student in students:
                    if (
                        other_student is not student
                        and other_student["id"].casefold() == new_id.casefold()
                    ):
                        print("That Student ID is already being used!")
                        return

            # Validate the new average
            while True:
                try:
                    new_average = input(
                        f"New General Average [{student['average']:.2f}]: "
                    ).strip()

                    if new_average == "":
                        new_average = student["average"]
                    else:
                        new_average = float(new_average)

                        if not 0 <= new_average <= 100:
                            print("Invalid average! Enter a value from 0 to 100.")
                            continue

                    break

                except ValueError:
                    print("Invalid input! Please enter a numeric average.")

            # Update the student information
            if new_id != "":
                student["id"] = new_id

            if new_name != "":
                student["name"] = new_name

            if new_course != "":
                student["course"] = new_course

            student["average"] = new_average

            # Save the updated records to the file
            save_students(students)

            print("\nStudent record successfully updated!")
            return

    print("Student record not found!")


# Function for displaying the program menu
def show_menu():
    print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
    print("[1] Add Student")
    print("[2] Display All Students")
    print("[3] Search Student by ID")
    print("[4] Update Student Information")
    print("[5] Exit")


# Main program
students = load_students()

print("Student records loaded successfully!")
print("Total Records:", len(students))

while True:
    show_menu()

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        add_student(students)

    elif choice == "2":
        display_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        update_student(students)

    elif choice == "5":
        print("Thank you for using the Student Information File System!")
        break

    else:
        print("Invalid choice! Please select from 1 to 5.")
