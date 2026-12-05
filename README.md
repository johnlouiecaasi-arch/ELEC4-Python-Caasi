
# ELEC 4 - Python Programming

## Student Information

Name: John Louie C. Caasi  
Section: IV-BSIT-A  
Course: ELEC 4 - Python Programming  
University: Pangasinan State University Lingayen Campus

## About the Repository

This repository contains my self-paced learning activities
for ELEC 4 - Python Programming, covering Set 1 and Set 2.

These activities demonstrate the application of functions,
modules, lists, sets, input validation, exception handling,
file operations, recursion, object-oriented programming,
encapsulation, inheritance, and polymorphism.

## Set 1 Activities

| Activity | Description | Folder |
| --- | --- | --- |
| P1 - Student Grade Calculator | Calculates the average, highest, and lowest grades and determines pass or fail status. | [View Activity](set1/p1/) |
| P2 - Custom Module: student_utils | Generates a student grade report using reusable functions from a custom module. | [View Activity](set1/p2/) |
| P3 - Student Record Manager | Adds, removes, searches, and displays student names while preventing duplicate entries. | [View Activity](set1/p3/) |
| P4 - Safe Menu Program | Handles invalid inputs, division by zero, missing files, and invalid menu selections. | [View Activity](set1/p4/) |

## Set 2 Activities

| Activity | Description | Folder |
| --- | --- | --- |
| P5 - Student Information File System | Stores, displays, searches, and updates student records using a text file with input validation and exception handling. | [View Activity](set2/p5/) |
| P6 - Recursion Toolkit | Demonstrates recursive functions for factorial, Fibonacci sequence, sum of numbers, and searching for an item. | [View Activity](set2/p6/) |
| P7 - Student Management System with Classes | Demonstrates classes, objects, methods, encapsulation, student record updates, and grade validation. | [View Activity](set2/p7/) |
| P8 - Inheritance and Polymorphism | Demonstrates inheritance, parent and child classes, method overriding, and polymorphism using Student and Teacher objects. | [View Activity](set2/p8/) |

## Requirements

- Python 3
- Visual Studio Code or any Python editor

## How to Run the Activities

Open the repository in your code editor and execute the
following commands in the terminal from the repository
root directory unless otherwise specified.

## Set 1 - Program Execution

### P1 - Student Grade Calculator

```bash
python set1/p1/p1_grade_calculator.py
```

Sample Output:

![Student Grade Calculator](set1/p1/screenshots/p1_01_average.png)

[View all P1 screenshots](set1/p1/screenshots/)

### P2 - Custom Module: student_utils

```bash
python set1/p2/p2_main.py
```

Sample Output:

![Student Grade Report](set1/p2/screenshots/p2_output.png)

[View all P2 screenshots](set1/p2/screenshots/)

### P3 - Student Record Manager

```bash
python set1/p3/p3_record_manager.py
```

Sample Output:

![Student Record Manager](set1/p3/screenshots/p3_05_display.png)

[View all P3 screenshots](set1/p3/screenshots/)

### P4 - Safe Menu Program

```bash
cd set1/p4
python p4_exceptions.py
```

Use `sample.txt` to test the open file option.

After exiting the program, return to the repository root:

```bash
cd ../..
```

Sample Output:

![Exception Handling](set1/p4/screenshots/p4_02_zero_division.png)

[View all P4 screenshots](set1/p4/screenshots/)

## Set 2 - Program Execution

### P5 - Student Information File System

```bash
cd set2/p5
python p5_file_system.py
```

The program uses `students.txt` to store student records.
It allows users to add, display, search, and update student
information while saving changes to the file.

After exiting the program, return to the repository root:

```bash
cd ../..
```

Sample Output:

![Student Information File System](set2/p5/screenshots/p5-02-display-records.png)

[View all P5 screenshots](set2/p5/screenshots/)

[View student records](set2/p5/students.txt)

### P6 - Recursion Toolkit

```bash
python set2/p6/p6_recursion.py
```

The program demonstrates four recursive functions:
factorial, Fibonacci, sum of numbers, and recursive search.
Users can select a function through the program menu.

Sample Output:

![Recursion Toolkit](set2/p6/screenshots/p6-01-factorial.png)

[View all P6 screenshots](set2/p6/screenshots/)

### P7 - Student Management System with Classes

```bash
python set2/p7/p7_classes.py
```

The program uses Student, Subject, and Section classes
to demonstrate object-oriented programming. It also uses
a private grade attribute with getter and setter methods
to demonstrate encapsulation and grade validation.

Sample Output:

![Student Management System](set2/p7/screenshots/p7-04-updated-records.png)

[View all P7 screenshots](set2/p7/screenshots/)

### P8 - Inheritance and Polymorphism

```bash
python set2/p8/p8_inheritance.py
```

The program uses Person as the parent class and Student
and Teacher as child classes. It demonstrates inheritance
using super(), method overriding, and polymorphism by
calling the same method on different objects.

Sample Output:

![Inheritance and Polymorphism](set2/p8/screenshots/p8-04-polymorphism-demonstration.png)

[View all P8 screenshots](set2/p8/screenshots/)

## Completion Status

| Set | Activities | Status |
| --- | --- | --- |
| Set 1 | P1, P2, P3, P4 | Completed |
| Set 2 | P5, P6, P7, P8 | Completed |

All eight programming activities include Python source
code and screenshots demonstrating their functionality.
